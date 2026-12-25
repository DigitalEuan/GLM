# The phantom-hunt certificate folder — exact rational Cohn–Elkies certificates and the E8 shells

## Tier 0 — the coarse read

**Question.** Does folder `phantom-hunt-certrep/` of the supplied `dimensions_aristotle` item — the second-sortie phantom-hunt certificate-reproduction sequence — give the GLM a real exact instrument, and do its five stored rational certificates and E8 shell counts hold under an independent exact check?

**Verdict.** The folder gives an exact verifier. All five stored rational certificates (`d = 1, 2, 3, 4, 8`) satisfy every condition exactly when checked in `Fraction`: the Laguerre identity, `U(0) = 1`, the exact double root at `T_p` with `G > 0` beyond it, the exact double zeros at the `omegas` with `W > 0` beyond `0`, the bound square `beta^d / V(0)^2`, the 40-digit decimal within half a unit in the last place, and the parity law with odd degree. The E8 shell counts by direct enumeration match `240 sigma_3(n)` and the stored log. Four perturbations of a certificate are refused, the folder's own unused opposite-sign dual helper refuses all five, and every exact bound square does clear the achieved density. The float LP search, the 40-digit Poisson check, the d=23 smoke certificate and the d=24 no-cert row are refused or left open.

**Deciding figure.** All eight marks H1–H8 met: the five exact certificates have degrees `m = 17, 13, 11, 11, 11` (all odd) and certified centre-density bounds `0.5501129521326115233398278170814521677134` (d=1), `0.3821517438090745659917209029358726516348` (d=2), `0.3919833655673979424974101393282220744057` (d=3), `0.3370334763120019185151419314286347820836` (d=4) and `0.2713377734826903633082345310882526974884` (d=8); the E8 shell counts are `240, 2160, 6720, 17520, 30240, 60480` at squared norm 2..12; the audit marks M1–M6 are met 6/6.

**Recomputed by.** `glm_universal.reasoning.cohn_elkies.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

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
| H1 | the folder read | all 26 files of `phantom-hunt-certrep/` are classified by type and role; `MANIFEST.txt`'s 25 entries are compared with the disk and any listed file missing from disk is named; `phantom-hunt-certrep/` moves from `unread` to `taken` in the `dimensions_aristotle` folder register; supplied bytes are unchanged | met — all 26 files classified (8 Python, 6 JSON, 6 logs, CSV, text, 2 markdown, TeX, `.DS_Store`); 24 of the 25 manifest entries are present and match sha256 and size, and `report/report.pdf` is listed but absent from the supplied folder; `phantom-hunt-certrep/` moves to `taken`; supplied bytes unchanged (§8.1) |
| H2 | the exact engine rebuilt | in `Fraction` only: Laguerre basis `L_j^(alpha)`, exact monomial ↔ Laguerre round trip, Sturm root count on half-lines, exact multiplicity audit, half-line positivity; the 5 Gate 0 self-tests and the 7 Gate D certifier self-tests reproduce their stored outcomes | met — the rebuilt engine reproduces all 12 self-tests (G0.1–G0.5 and GD.1–GD.7) true (§8.2) |
| H3 | the five stored certificates | for every `d` in 1, 2, 3, 4, 8: `U_monomial` equals `from_laguerre(U_laguerre, d/2 - 1)` and `V_monomial` equals `from_laguerre([(-1)^j a_j], d/2 - 1)`; `U(0) = 1`; `mult(U, T_p) = 2` with negative Taylor coefficient and `G = -U/(t - T_p)^2` positive on `[T_p, oo)`; each `omega` is an exact double root of `V`; `W = V / prod (t - omega)^2` has `W(0) > 0`, `lc(W) > 0` and no distinct root in `(0, oo)`; `V0 = V(0)`; `bound_square_exact = beta^d / V0^2`; `bound_decimal_40` is the nearest 40-significant-digit decimal to `sqrt(bound_square_exact)`, checked in exact integer arithmetic | met — every check passes for all five (Laguerre identities, U0 = 1, V0 > 0, U double root at T_p with G positive beyond, V double zeros at the omegas with W positive beyond, V0 = V(0), bound square exact, decimal nearest); degrees 17, 13, 11, 11, 11 and bounds as in the deciding figure (§8.3) |
| H4 | the parity law | the leading-coefficient identity `lc(V) / lc(U) = (-1)^m` and `lc(U) = -lc(G)` holds exactly on every certificate; every certified degree `m` is odd; with `G > 0` beyond `T_p` and `V >= 0` beyond `0` the exact sign identity forces `m` odd | met — `lc(V) = (-1)^m lc(U)` on all five, `lc(U) < 0`, `lc(V) > 0`, every degree `m` is odd; the sign derivation gives the parity law (§8.4) |
| H5 | the E8 shells | direct enumeration of the E8 lattice vectors gives `240, 2160, 6720, 17520, 30240, 60480` at squared norm 2, 4, 6, 8, 10, 12, equal to `240 sigma_3(n)` and to the stored `gateC_poisson.log` | met — direct enumeration gives {2: 240, 4: 2160, 6: 6720, 8: 17520, 10: 30240, 12: 60480}, equal to `240 sigma_3(n)` and to the stored log (§8.5) |
| H6 | the controls and refusals | at least four perturbations of a stored certificate are rejected by the exact verifier (a changed `T_p`, a changed `omega`, a sign-flipped `V`, a deleted double factor); the folder's unused `ph_core.certify_dual_halfline` refuses every stored certificate because its sign is the opposite of the Cohn–Elkies `V >= 0` condition; and every exact `bound_square_exact` strictly exceeds the square of the achieved centre density (`1/4, 1/12, 1/32, 1/64, 1/256` for `d = 1, 2, 3, 4, 8`) | met — all four perturbations refused; a tiny good case accepted and a tiny broken case refused; the folder's opposite-sign helper refuses all five (W(T_q) > 0); every bound square strictly exceeds the achieved square (§8.6) |
| H7 | what is taken, refused or left open | the folder's claims are classified in a table: the exact certificate verifier and E8 shell counts taken; the float LP search, the 40-digit mpmath Poisson check, the d=23 smoke certificate, the d=24 no-cert row and the published values refused or named as not taken; the item's own gate report read as the item's claim, not re-run | met — the classification table is §8.7; the float LP, the 40-digit Poisson check, the d=23 smoke certificate and the d=24 no-cert row are named as not taken; the gate report is read as the item's claim (§8.7) |
| H8 | available to the GLM | `reasoning/cohn_elkies.py` holds the audit in integers and `Fraction` only (no float); `tool cohn elkies` and its English routes answer with the marks first; `tools cohn-elkies` answers on the command line; focused tests pass; the `dimensions_aristotle` record carries `glm_use` and the evidence; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | met — `reasoning/cohn_elkies.py` uses integers and `Fraction` only (no float site); `tool cohn elkies` with two English routes and CLI `tools cohn-elkies` answer with marks M1–M6 (6/6) first; `test_cohn_elkies.py` 13 passed in 6.43 s; `test_idle_parts.py` 18 passed in 11.87 s; the record carries `glm_use`; no held check ran; no stored measurement was changed or retaken; no Lean verification is claimed (§8.8) |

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
* `src/glm_universal/constants.py` — the folder path constant `PHANTOM_HUNT_ITEM`.
* `src/glm_universal/tests/test_cohn_elkies.py` — the focused tests; `src/glm_universal/tests/README.md` — its row.
* `source_material/INTAKE.yaml` — the `dimensions_aristotle` record: `glm_use`, evidence and next step.

## 8. The result

**Closed 20 December 2026 (Phase 406).** All eight marks H1–H8 are met. The exact audit lives in `glm_universal.reasoning.cohn_elkies.audit`; `tool cohn elkies` and the CLI `tools cohn-elkies` print the six module marks M1–M6 before the figures. The verdict is narrow: the five stored rational certificates are verified exactly, with their parity law and the E8 shell counts; the float LP search, the 40-digit Poisson check, the smoke certificate and the no-cert row are not taken.

### 8.1 The folder read (H1)

The 26 files are read and classified:

* **8 Python:** `src/ph_core.py` (exact polynomial ring, Laguerre basis, Sturm chain, multiplicity audit, half-line certifiers), `src/ph_lp.py` (the structured LP search and `certify_structured`), `src/ph_duality.py` (Gate A symbolic Fourier duality plus numeric Bessel witnesses, needs sympy and mpmath), `src/ph_lattices.py` (Gate C Poisson checks and E8 shell enumeration, imports mpmath), `src/run_gates.py` (the gate orchestrator, imports mpmath), `src/smoke_core.py` (engine smoke test), `src/hunt_d23.py` (the d=23 protocol gate), `src/diag_plain_lp.py` (the unbounded plain LP diagnostic, imports numpy/scipy).
* **5 certificate JSONs:** `certs/d1_cert.json`, `d2_cert.json`, `d3_cert.json`, `d4_cert.json`, `d8_cert.json`; plus `gate_verdicts.json` (the gate verdicts and the best certificate copies, 55,169 bytes).
* **6 logs:** `logs/gate0_engine.log`, `gateA_duality.log`, `gateB_reproduction.log`, `gateC_poisson.log`, `gateD_certifier.log`, `gateE_d23gate.log`.
* **Other:** `comparison_table.csv`, `MANIFEST.txt`, `README.md`, `gate_report.md`, `report/report.tex`, `.DS_Store`.

`MANIFEST.txt` lists **25** entries with sha256 and size. **24 of the 25 are present and match both sha256 and size**; `report/report.pdf` is listed but is **not in the supplied folder**. `MANIFEST.txt` itself and `.DS_Store` are on disk and are not in the manifest's list. Folders repeated inside the item are the folder's own: `report/report.pdf` is the only missing listed file. Folder `phantom-hunt-certrep/` moves from `unread` to `taken` in the `dimensions_aristotle` register. No supplied byte is changed.

### 8.2 The exact engine rebuilt (H2)

The module rebuilds the polynomial ring over `Fraction`, the Laguerre coefficients `L_j^(alpha)`, the exact monomial ↔ Laguerre map, the square-free Sturm chain and root count on a half-line, the exact multiplicity audit and the half-line positivity test. The folder's 12 self-tests all reproduce:

* **Gate 0 (5 of 5):** `L_1^(3) = 4 - t`, `L_2^(3) = 10 - 5t + t^2/2`, `L_1^(-1/2) = 1/2 - t`; monomial ↔ Laguerre round-trip for `alpha = 1/2, 3, 11`; Sturm counts on `(t-1)(t-2)(t-3)` in `(0, 10)`, `(3/2, 5/2)`, `(4, oo)` and `(0, 5)` equal 3, 1, 0, 3; the multiplicity audit on `(t-3)^2 (t-5)` gives `(2, -2)` at 3 and 1 at 5; `(t-3)^2 + 1` passes the positivity certifier at 3 and `5 - t` fails it.
* **Gate D (7 of 7):** `-(t-4)^2(t+1)` is admitted with multiplicity 2 and a negative Taylor coefficient; `+(t-4)^2(t+1)` touches from above; `(t-4)(-t-7)` is a simple crossing; `(t-2)^2(t^2+1)` divides exactly by `(t-2)^2`, with `W(0)=1` and no root in `(0, oo)`; `(t-2)(t^2+1)` leaves a remainder; `(t-2)^2(t-4)` leaves `W = t-4` with one root in `(0, oo)`; `5 - t` on `[3, oo)` is rejected.

### 8.3 The five stored certificates (H3)

Every exact check passes for every `d` in `{1, 2, 3, 4, 8}`:

* the Laguerre identity: `U_monomial = from_laguerre(U_laguerre, d/2 - 1)` and `V_monomial = from_laguerre([(-1)^j a_j], d/2 - 1)`;
* `U(0) = 1`, `V(0) = V0 > 0`;
* `U` has an exact double root at `T_p` with negative Taylor coefficient and `G = -U/(t - T_p)^2` positive on `[T_p, oo)` (0 roots in `(T_p, oo)`);
* every `omega` is an exact double root of `V`, and `W = V / prod (t - omega)^2` has `W(0) > 0`, `lc(W) > 0` and 0 roots in `(0, oo)`;
* `bound_square_exact = beta^d / V0^2`;
* `bound_decimal_40` is the nearest decimal to `sqrt(bound_square_exact)` at its stored number of decimal places (within half a unit in the last place, `(D - half)^2 < B < (D + half)^2` in exact integers).

| d | m | beta | T_p | omega | bound (centre density) |
|---|---|---|---|---|---|
| 1 | 17 | 1 | 1256637/50000 | 157079/100000 | 0.5501129521326115233398278170814521677134 |
| 2 | 13 | 1 | 1256637/50000 | 209439/100000 | 0.3821517438090745659917209029358726516348 |
| 3 | 11 | 1 | 1256637/50000 | 314159/50000 | 0.3919833655673979424974101393282220744057 |
| 4 | 11 | 1 | 1256637/50000 | 314159/100000 | 0.3370334763120019185151419314286347820836 |
| 8 | 11 | 6/5 | 376991/12500 | 376991/50000 | 0.2713377734826903633082345310882526974884 |

### 8.4 The parity law (H4)

On all five certificates `lc(V) = (-1)^m lc(U)` exactly, `lc(U) < 0`, `lc(V) > 0`, and every degree `m` is odd (`17, 13, 11, 11, 11`). The sign derivation: `U = -(t - T_p)^2 G` with `G > 0` beyond `T_p` forces `lc(G) > 0` and `lc(U) < 0`; the alternating Laguerre transform gives `lc(V) = (-1)^m lc(U)`; `V >= 0` beyond `0` with `W > 0` forces `lc(V) = lc(W) > 0`; so `(-1)^m = -1` and `m` is odd for the structured family.

### 8.5 The E8 shells (H5)

Direct enumeration of the E8 lattice vectors (`E8 = {x in Z^8 or Z^8 + (1/2)^8 : sum x_i even}`) gives `{2: 240, 4: 2160, 6: 6720, 8: 17520, 10: 30240, 12: 60480}`. This equals `240 sigma_3(n)` for `n = 1..6` (`240, 2160, 6720, 17520, 30240, 60480`) and equals the six counts in the stored `logs/gateC_poisson.log`. The folder's formula is confirmed, and the enumeration is independent of it.

### 8.6 The controls and refusals (H6)

* **Four perturbations refused:** a changed `T_p` (the double root is lost), a changed `omega`, a negated `V`, and `V` with its double factor deleted are each rejected by the exact verifier.
* **Synthetic good and bad:** `U = -(t-4)^2(t - 1/16)` with `U(0)=1` is accepted and `(t-4)^2/16` (a double contact from above) is refused; `V = (t-2)^2(t^2+1)` is accepted and `(t-2)^2(t-4)` is refused.
* **The folder's own opposite-sign helper:** `ph_core.certify_dual_halfline` requires `W(T_q) < 0`; on all five stored certificates `W(omega) > 0`, so the helper refuses every one. It is called only in `smoke_core.py` and never by the pipeline; `ph_lp.certify_structured` certifies with the Cohn–Elkies sign `V >= 0` (`W > 0`). The audit uses that sign and records the mismatch.
* **Exact tripwire:** every `bound_square_exact` strictly exceeds the exact square of the achieved centre density (`1/4, 1/12, 1/32, 1/64, 1/256` for `d = 1, 2, 3, 4, 8`), so all five certified bounds are valid upper bounds and above the achieved values.

### 8.7 What is taken, refused or left open (H7)

| folder claim | classification |
|---|---|
| the five stored certificates carry the exact rational structure | proved by exact check (all five) |
| the parity law: odd degree for the structured family | proved by exact leading-coefficient identity and sign on all five |
| E8 shell counts `240 sigma_3(n)` at squared norm 2..12 | proved by direct enumeration and matching the stored log |
| the four stored certificate bounds (centre density) | verified as certified upper bounds; strictly above the achieved densities |
| the float LP search, the "cancellation ray" and the bound search | not taken: float LP (numpy/scipy, D7 forbids float on a result path) |
| the 40-digit mpmath Poisson identity check (Gate C, Gate A numeric leg) | not taken: numeric check, mpmath absent from `.venv` |
| the d=23 smoke certificate and the d=24 no-cert row | not taken: only the five stored certificates are audited |
| the published LP values and any new optimisation | left open: not re-derived or reproduced here |
| the folder's own gate report (`gate_report.md`, all gates PASS) | read as the item's claim, not re-run here |
| `ph_core.certify_dual_halfline` as a certifier | refused: opposite sign (`W < 0`) against the actual `V >= 0` pipeline certifier |

**Taken on the answering path:** the exact certificate audit `audit`, marks M1–M6, `tool cohn elkies` with two English routes, `tools cohn-elkies`, and 13 focused tests. **Left open:** the float LP, the numeric Poisson check, the d=23/d=24 rungs, any new Cohn–Elkies optimisation, and a Lean proof.

### 8.8 The instrument and checks (H8)

`reasoning/cohn_elkies.py` reads the supplied certificates read-only, uses integers and `Fraction` only, and `exactness.module_float_sites` reports no float site. `tool cohn elkies` answers with the six marks first and has English routes (`what is the cohn elkies bound of dimension 2`, `show the cohn elkies certificates`); `tools cohn-elkies` answers on the command line; both were seen to exit 0 with the figures above. `tests/test_cohn_elkies.py` has 13 tests and passed in 6.43 s; `tests/test_idle_parts.py` passed 18 tests in 11.87 s. `intake use dimensions_aristotle` ran the GLM route and recorded a pass. No held check ran; no stored measurement was retaken or changed; no Lean verification is claimed.

*Last altered 20 December 2026 (Phase 406: the pre-registered phantom-hunt certificate folder read is closed; all eight marks H1–H8 are met, the exact audit is in `reasoning/cohn_elkies.py`, and §8 records the taken, refused and left-open claims).*
