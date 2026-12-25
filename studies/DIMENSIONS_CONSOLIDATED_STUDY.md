# The consolidated edition — 140 exact certificates, their ledgers, and the package defects

## Tier 0 — the coarse read

**Question.** Does folder `Designed-Dimensions_consolidated/` of the supplied `dimensions_aristotle` item give the GLM exact checkable results, and do its claims hold: the 140 stored rational certificates, the sortie-3 and sortie-4 ledgers, the frontier and comparison tables, the gate verdicts, the TeX package and the package manifest?

**Verdict.** The exact certificate content holds. All 140 stored rational certificates pass their exact conditions and the achieved-density tripwire: 5 sortie-2, 24 sortie-3 and 111 sortie-4 certificates. The sortie-4 ledger has 183 rows (111 certified, 72 failed) and its 111 certified rows match the 111 certificate files exactly. The sortie-3 ledger has 76 rows (26 ok, 50 failed) and the `R_d3_m11_b1.0` tag collision is reproduced: the file holds `0.301443`, while the best ledger body is `0.271386`. The 17-row frontier table, six-row comparison table, six gate verdicts, the `28.515043` d=23 smoke bound and the report anchors hold. The TeX package has 13 files, 133 labels and 303 references, with 0 undefined references and 0 missing figures. The package has defects: `Designed-Dimensions_Study.pdf` and a `__pycache__` `.pyc` are listed but absent; the README's "No RNG, no hashing, anywhere" statement is contradicted by 15 random sites; 9 hardcoded `/home/z` paths occur in 8 files; and 4 figures are not included in the TeX. The 111 sortie-4 pinned certificates do not all use the fixed floor5 contact of the earlier sortie format: 70 have `T_p_cert = floor5(8*pi*beta)` and 41 have `T_p_cert = T_p`; every `U` is certified at `T_p_cert`. All eight marks H1-H8 and audit marks M1-M6 are met 6/6.

**Deciding figure.** 199 files (4,242,711 bytes); 140 exact certificates; d=4 record `P_d4_m11_b1.2_tp0.95_z1.15` at `0.262035` (floor `0.262034`); sortie-3 26 ok / 50 failed; sortie-4 111 exact matches / 72 failed; 13 TeX files, 303 references, 4 unused figures; 6 perturbations refused.

**Recomputed by.** `glm_universal.reasoning.dimensions_consolidated_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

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

All eight marks H1-H8 are met and the audit marks M1-M6 are met 6/6. The measurement is `glm_universal.reasoning.dimensions_consolidated_audit.audit`.

### 8.1 The folder read, manifest and checksums (H1, M1)

The folder holds **199 files, 4,242,711 bytes**: 141 JSON (140 certificates and `gate_verdicts.json`), 21 Python, 13 TeX, 12 PNG, 3 markdown, 2 CSV, 2 JSONL, one text, one BibTeX, one HTML, one `CHECKSUMS.sha256` and one `.DS_Store`.

`MANIFEST.txt` has **198 entries**: **196 present and 196 matching** their full SHA-256 and byte size, **2 absent** (`Designed-Dimensions_Study.pdf` and `phantom-hunt/src/__pycache__/sortie4_pinned.cpython-312.pyc`), and **3 extra** (`.DS_Store`, `CHECKSUMS.sha256`, `MANIFEST.txt`). `CHECKSUMS.sha256` also lists 198 entries with the same 196 matches, 2 absent and 3 extra. No supplied file was edited and no `__pycache__` was made in the folder.

### 8.2 Source inventory and claims (H2, M2)

The **21 Python files** split into **6 top-level scripts** and **15 `phantom-hunt/src/` modules**; 5 are sortie-3 modules and `sortie4_pinned.py` is present. The AST scan finds **12 files** that import absent libraries (scipy, sympy, mpmath, matplotlib), **21 files** with float, clock or math sites, and totals: 618 float literals, 200 float calls, 77 clock calls, 28 math calls, 15 random sites, 0 hash sites and 23 write sites. **9 hardcoded `/home/z` paths** occur in **8 files**. The README's "No RNG, no hashing, anywhere" statement is contradicted by the 15 random sites; the float scout wording is also outrun by the source float sites.

### 8.3 The 140 stored certificates (H3, M3)

All **140 certificates verify exactly**: **5 sortie-2** (`d=1,2,3,4,8`), **24 sortie-3**, and **111 sortie-4 pinned**. Every certificate passes its format's exact conditions and every bound square clears the achieved density:

* **sortie-2 (5):** Laguerre identity, `U(0)=1`, `V(0)=V0>0`, double contact, positive dual, exact bound square, nearest 40-digit decimal and odd degree;
* **sortie-3 (24):** alternating Laguerre relation, odd degree, double roots, `T_p = floor5(8*pi*beta)`, leading-coefficient parity, bound square and stored tripwire;
* **sortie-4 pinned (111):** alternating Laguerre relation, odd degree, `U(0)=1`, `V(0)=V0>0`, exact double contact at **`T_p_cert`**, dual double-root census equal to `nomega`, leading-coefficient parity and bound square.

**Format finding.** The pre-registration assumed `T_p = floor5(8*pi*beta)` for every certificate. The 111 pinned certificates do not all use that rule: **70** have `T_p_cert = floor5(8*pi*beta)` and **41** have `T_p_cert = T_p`; every `U` is certified at `T_p_cert`, and `T_p_cert < 8*pi*beta`. The verifier checks the pinned format's actual condition and records this difference.

The best certified bound per dimension is:

| d | best certificate | bound (6 dp) | floor (6 dp) |
|---|---|---|---|
| 1 | `R_d1_m11_b1.0` | 0.539906 | 0.539905 |
| 2 | `R_d2_m11_b1.0` | 0.363743 | 0.363743 |
| 3 | `P_d3_m11_c0.4_b1.1_tp0.95` | 0.298533 | 0.298533 |
| 4 | `P_d4_m11_b1.2_tp0.95_z1.15` | **0.262035** | **0.262034** |
| 8 | `d8_cert` | 0.271338 | 0.271337 |
| 23 | `P2_d23_b0.95_tp0.97_z1.5` | 1108.743693 | 1108.743692 |

The d=4 record certificate verifies exactly and its rounded bound `0.262035` and the count `111` agree with the README. The separate gate smoke bound for d=23 is `28.515043`; it is stored in `gate_verdicts.json`, not as one of the 140 certificate files.

### 8.4 The two ledgers against the files (H4, M4)

* **Sortie-3 ledger:** **76 rows**, **26 ok**, **50 failed**, 70 distinct tags, 24 distinct ok tags, 24 certificate files; all 26 ok bodies verify, including **2 extra ledger bodies**; tags match; the total time is `4411/5` s. The duplicate tags are `R_d3_m11_b1.0`, `R_d3_m15_b1.0` and `R_d3_m19_b1.0` (three rows each); the known collision is reproduced: the `R_d3_m11_b1.0` file rounds to `0.301443`, while the best ledger body rounds to `0.271386`.
* **Sortie-4 ledger:** **183 rows**, **111 ok**, **72 failed**, 183 distinct tags, 111 certificate files; all 111 certified rows match their certificate file exactly (degree, beta, `T_p`, `T_p_cert`, `V0`, `a_laguerre`, bound square, engine and tripwire); total time `2617/10` s.

### 8.5 Tables, gates and anchors (H5, M4)

The **17-row frontier table** matches the sortie-3 best ledger bodies on every row, including the `gate-smoke-d23-m9` row at `28.515043` (degree 9, no omega, V0 dash). The **six-row comparison table** has five `CERTIFIED` rows (d=1,2,3,4,8) whose degree, beta, rounded bound and tripwire all match the sortie-2 certificates, plus the no-cert row. All **six gate flags** (`gate0`, `gateA`-`gateE`) are true; the five `best` bodies match the sortie-2 certificates; the d=23 smoke bound rounds to `28.515043`; and all seven checked `SORTIE3_REPORT` anchors are present.

### 8.6 TeX and package defects (H6, M5)

The **13 TeX files** have **133 labels**, **303 references**, **0 duplicate labels**, **0 undefined references**, and **8 `\includegraphics` uses**; all included files exist. There are **12 PNG figures**, with **4 unused figures** not named or included in the TeX (`fig1_forbidden_zone.png`, `fig2_magic_margin.png`, `fig3_noise_balls.png`, `fig4_workflow.png`). The README says 55 pages; the PDF is absent, so that page count is not checked. The five recorded defects are: PDF listed but absent; `__pycache__` `.pyc` listed but absent; README no-RNG/no-hashing statement contradicted; hardcoded `/home/z` output paths; figures not included in TeX.

### 8.7 Cross-folder relation (H7, M5)

The **24 sortie-3 certificates** are byte-identical to the 24 certificates in `sortie3-package/`, and the **5 sortie-2 certificates** match the 5 files in `phantom-hunt-certrep/certs/` by content. The **111 sortie-4 certificates** have **no match** in the other earlier certificate folders, and all 111 match the nested archive copy under `lattice_studies/source_material/paper/consolidated/phantom-hunt/certs/sortie4/`. Relative-path comparisons also give 18 same-relative files with `Designed-Dimensions_fourth-sortie`, 55 with `sortie3-package`, 27 with `Designed-Dimensions_fifth-sortie` and 5 with `sortie6-package`; `lattice_studies` holds 198 of the 199 consolidated files by content.

### 8.8 Controls and perturbations (H8, M6)

Every one of the 140 verified bounds clears its dimension's exact achieved-density square, with 0 tripwire violations. Six perturbations are refused: a changed Laguerre coefficient in a sortie-4 certificate, a changed bound square, a changed `T_p_cert`, a flipped sortie-4 ledger bound, a changed frontier-table bound, and a changed README anchor. The focused test file passes 8 tests; `tool dimensions consolidated` and `tools dimensions-consolidated` answer from the exact audit with marks first.

No held check ran, no supplied script was imported or run, no stored measurement was retaken and no Lean verification is claimed.
