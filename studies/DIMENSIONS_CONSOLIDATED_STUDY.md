# The consolidated edition — 140 exact certificates, their ledgers, and the package defects

## Tier 0 — the coarse read

**Question.** Does folder `Designed-Dimensions_consolidated/` of the supplied `dimensions_aristotle` item give the GLM exact checkable results, and do its claims hold: the 140 stored rational certificates, the sortie-3 and sortie-4 ledgers, the frontier and comparison tables, the gate verdicts, the TeX package and the package manifest?

**Verdict.** Pending measurement.

**Deciding figure.** Pending measurement.

**Recomputed by.** `glm_universal.reasoning.dimensions_consolidated_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the intake round of Phase 431 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `dimensions_aristotle/Designed-Dimensions_consolidated/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `dimensions_aristotle` is at *tested* in the intake ledger. Its studies already took `phantom-hunt-certrep/`, `explorations/`, `sortie6-package/`, `Designed-Dimensions_fifth-sortie/`, `Designed-Dimensions_fourth-sortie/`, `sortie3-package/`, `lattice_studies/`, `design-track/` and its early sections. The item's D23 register still names `Designed-Dimensions_consolidated/` and `RequestProject/`. `RequestProject/` holds five Lean files and needs the owner's build; this round reads the owner-free folder `Designed-Dimensions_consolidated/`.

The folder is [`source_material/ToDo/dimensions_aristotle/Designed-Dimensions_consolidated`](../source_material/ToDo/dimensions_aristotle/Designed-Dimensions_consolidated). It is the package README describes: the consolidated edition's LaTeX source, figures and scripts, the Golay-Leech and conjecture/attack scripts, and the phantom-hunt pipeline with `phantom-hunt/src/`, sortie-2 certificates (`certs/`), 24 sortie-3 certificates (`certs/sortie3/`), 111 sortie-4 certificates (`certs/sortie4/`), two JSONL ledgers, two CSV tables and `gate_verdicts.json`.

## 1. What the folder offers, and what is taken

The folder offers the consolidated edition's exact-certificate package:

* the **140 stored rational Cohn–Elkies certificates**: 5 second-sortie certificates (`d = 1, 2, 3, 4, 8`), 24 third-sortie certificates, and 111 fourth-sortie pinned certificates;
* the **sortie-3 ledger** (76 rows) and **sortie-4 ledger** (183 rows), with their tag, degree, success, bound, time and failure records;
* the **frontier table** (17 rows) and the **comparison table** (published and achieved anchors);
* `gate_verdicts.json`, `gate_report.md`, `SORTIE3_REPORT.md`, the README, `MANIFEST.txt` and `CHECKSUMS.sha256`;
* the **TeX source** (13 TeX files, a BibTeX file, cover HTML and 12 PNG figures);
* **21 Python files**: six top-level compute/plot scripts and 15 `phantom-hunt/src/` modules, including `sortie4_pinned.py` and carried earlier-sortie shells.

**What is taken this round** is the exact, checkable content: the folder inventory and manifest/checksum status; the source inventory, dependencies and determinism claims; all 140 certificates verified in `Fraction`; the ledgers and their agreement with the certificate files; the tables, gate verdicts and report anchors; the TeX references and figures; cross-folder byte identity; and the exact tripwire and refusal controls.

**Left open (not taken):** running supplied LP/flight scripts that need numpy, scipy, sympy, mpmath, cvxpy or matplotlib and write to `/home/z/...`; the PDF's 55-page claim (the PDF is listed but absent); any new bound or certificate search; any Lean proof; and any timing, memory or benchmark claim from the stored `time` fields.

## 2. The questions

1. What files does the folder hold, and do its `MANIFEST.txt` and `CHECKSUMS.sha256` entries match the disk?
2. Which Python files are load-bearing, which need absent libraries or write outside the folder, and does the README's "no RNG, no hashing, anywhere" statement hold?
3. Do all 140 stored rational certificates pass every exact condition: Laguerre identity, odd degree, `U(0) = 1`, `V(0) = V0 > 0`, double contact at `T_p`, positive half-line dual, exact bound square, `T_p = floor5(8*pi*beta)`, and the achieved-density tripwire?
4. Do the stored sortie-3 and sortie-4 ledgers agree with the certificate files, including the repeated `R_d3_m11_b1.0` tag and all rows, tags and exact time sums?
5. Do the frontier table, comparison table, gate verdicts and report anchors agree with the exact certificates?
6. What defects does the folder carry: missing PDF, absent `__pycache__` entry, README determinism claim, hardcoded `/home/z/...` output paths, or broken TeX references?
7. Which files are byte-identical to the earlier supplied folders, and which certificates are new here?
8. Do five perturbations get refused, and does every verified certificate clear its dimension's achieved density?

## 3. The marks, declared before the code

The eight study marks are fixed now, before any module of the round exists:

* **H1 — folder and package files.** All files are classified with exact counts and bytes; the manifest and checksum entries are checked against the disk with stale, absent and extra files named; no `__pycache__` is made in the supplied folder.
* **H2 — source inventory and claims.** All 21 Python files are classified by role; the AST scan counts float, clock, math, random and write sites and absent-library imports; the README determinism statement is tested against the code and any contradiction is recorded.
* **H3 — 140 exact certificates.** Every stored certificate in the 5 sortie-2, 24 sortie-3 and 111 sortie-4 folders is verified exactly in `Fraction`; each format's conditions pass and the bounds are recorded.
* **H4 — ledgers against certificates.** The sortie-3 and sortie-4 ledgers are counted and joined exactly to their certificate files; duplicate tags, failed rows, exact time sums, extra ledger bodies and the sortie-4 111-row agreement are recorded.
* **H5 — tables, gates and anchors.** The frontier table, comparison table, gate verdicts and report/README anchors are checked against the exact certificates and ledgers; any stale or false published claim is recorded.
* **H6 — TeX and document checks.** All 13 TeX files are parsed, their labels and references and 12 figures are checked, and document defects (including the absent PDF and weak determinism statement) are recorded.
* **H7 — cross-folder relation.** Every file is compared by content hash with the sibling folders; byte-identical copies and new certificate files are counted.
* **H8 — tripwire and perturbations.** Every verified certificate clears its dimension's achieved density exactly; at least five altered certificate, ledger, table and anchor inputs are refused by the same verifiers.

The audit marks are also fixed now:

* **M1** — folder, manifest, checksum and no-cache checks hold.
* **M2** — source scan and README claim checks return exact counts and recorded defects.
* **M3** — all 140 certificates verify with their format-specific conditions.
* **M4** — both ledgers, frontier/comparison tables, gates and anchors join exactly.
* **M5** — TeX/document checks and cross-folder content comparison hold.
* **M6** — tripwire and perturbations hold, and all other audit marks are met.

## 4. Controls

* **Measured facts only.** File counts, hashes, certificate coefficients, bounds, roots, rows and reference counts are computed from the supplied files.
* **Exact arithmetic only.** The new module uses integers, `Fraction`, exact strings and integer square roots; no float is used on the result path.
* **Five perturbations.** The audit changes a sortie-4 certificate coefficient, a certificate bound square, a `T_p_cert`, a ledger bound, and a frontier-table/report anchor; each altered input must be refused or reported.
* **Tripwire.** For each verified certificate, its exact bound square is greater than the exact rational square of the best known achieved centre density in its dimension.
* **Read-only supplied folder.** No supplied file is edited, no supplied module is imported, and no bytecode or cache is written there.

## 5. Lean obligations

No Lean file is written this round. The finite claims (polynomial identities, exact root counts, rational bound squares, ledger and table joins) are exact integer and rational statements verified by execution; no Lean verification is claimed. The Lean obligations of `DIMENSIONS_ARISTOTLE_STUDY.md` §5 remain the owner's build.

## 6. What this round does not do

* It does not run the supplied LP flights, plotting scripts, gate computations or any module that needs numpy, scipy, sympy, mpmath, cvxpy or matplotlib.
* It does not claim a new packing bound or certificate; it audits the folder's exact claims and records where folder contents or prose differ.
* It does not edit, rename or date anything under `source_material/`; the supplied folder stays as supplied, and no `__pycache__` is made there.
* It does not run any held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement.

## 7. Files

* `source_material/ToDo/dimensions_aristotle/Designed-Dimensions_consolidated/` — the folder read (read only).
* `studies/DIMENSIONS_CONSOLIDATED_STUDY.md` — this study; `studies/DIMENSIONS_CONSOLIDATED_STUDY.yaml` — its manifest.
* `studies/DIMENSIONS_ARISTOTLE_STUDY.md` — its folder register: `Designed-Dimensions_consolidated/` moves from `named` to `taken`.
* `src/glm_universal/reasoning/dimensions_consolidated_audit.py` — the exact audit and its marks.
* `src/glm_universal/constants.py` — the folder path constant `CONSOLIDATED_ITEM`.
* `src/glm_universal/runtime/toolbox.py` (`tool dimensions consolidated`, its English routes), `src/glm_universal/tools.py` (`tools dimensions-consolidated`).
* `src/glm_universal/tests/test_dimensions_consolidated_audit.py` — the focused tests.
* `source_material/INTAKE.yaml` — the `dimensions_aristotle` record: `glm_use`, evidence and next step.

## 8. The result

Pending measurement.
