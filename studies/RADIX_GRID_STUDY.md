# Folder Radix Grid Pure Int — exact integer base-10 radix grid, audited exactly

## Tier 0 — the coarse read

**Question.** Does folder `radix_grid_pure_int/` of the supplied `exact_arithmetic_study` item — a 256×256 base-10 exactness grid, its pure-integer generator, three presentation formats, four figures and two notes — give the GLM exact reusable instruments, and do its finite integer and colour records hold when re-derived from the stored inputs?

**Verdict.** The exact finite integer and colour records hold and the PNG, formatting, entropy and application claims are refused. Folder `radix_grid_pure_int/` is read in full (13 files: 4 PNG, 2 Python, 2 text, one JSON, one CSV, one HTML, one XLSX plus `.DS_Store` 6,148 bytes; 2,822,374 bytes; SHA-256 `19454a1f...a634`). The generator is pure integer with 0 float literals and 0 float calls (default `precision_k=6`, executed 12), while the figure script is not run (5 float literals, numpy/matplotlib, undefined `grid`). All 65,536 cells in JSON, CSV, HTML and XLSX reproduce the integer formula: 8,333 exact, 57,203 noisy, 39,895 coprime, maximum ECW 7 and 255 colours. PNG pixels, workbook formatting and timestamps, the absent `#FFFF00` endpoint, qualitative entropy wording and the squares-packing application are refused. All eight marks F1-F8 are met.

**Deciding figure.** 8 of 8 marks F1-F8 met; 13 files, 2,822,374 bytes, SHA-256 `19454a1f...a634`; 65,536/65,536 cells match the integer formula (8,333 exact, 57,203 noisy, 39,895 coprime, max ECW 7, ECW histogram 8333/10962/15619/15365/9574/4424/1134/125, 255 colours, green 8,333, red 1,363, yellow 0); CSV, HTML and XLSX 65,536/65,536 colours agree; `tool radix grid` and `tools radix-grid` answer with marks F1-F8 first.

**Recomputed by.** `glm_universal.reasoning.radix_grid.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the intake round of Phase 425 (directives D23 and D7): the pre-registration of the D23 folder read of `exact_arithmetic_study/radix_grid_pure_int/`, written before any module of the round exists. It follows `EXACT_ARITHMETIC_STUDY.md` (the parent item study whose folder register leaves this folder named). Amended 21 December 2026 before any module exists: the F5 control now states the true remainder rule (zero exactly for exact cells, non-zero for every noisy cell); the earlier wording wrongly tied non-zero remainder to `g = 1`, and the application note's line count is stated as 18 `splitlines` lines (17 newline characters).*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `exact_arithmetic_study` is at *Lean written* in `source_material/INTAKE.yaml` and its disposition is `helps`; its parent study [`EXACT_ARITHMETIC_STUDY.md`](EXACT_ARITHMETIC_STUDY.md) covers the exact-arithmetic decisions, and its D23 register lists `radix_grid_pure_int/` as `named`. This round reads that folder: 13 files — 2 Python files, 2 text notes, 1 JSON grid, 1 CSV grid, 1 HTML table, 1 XLSX workbook and 4 PNG figures, plus a `.DS_Store` file. The module and tests are written after this pre-registration; §8 is written after the measurement.

The item is [`source_material/ToDo/exact_arithmetic_study`](../source_material/ToDo/exact_arithmetic_study) (kind: full study). Folder `radix_grid_pure_int/` holds 13 files and 2,822,374 bytes: 4 PNG, 2 Python, 2 text, 1 HTML, 1 JSON, 1 CSV and 1 XLSX, plus `.DS_Store` (6,148 bytes). Its non-cache folder digest, with a null byte between the relative path and the SHA-256 of each file in sorted path order, is `19454a1f02da307b57f26ecafa32bb39e55abc678b9ce3a0fd5428628d7fa634`.

## 1. What the folder offers, and what is taken

The folder offers one exact base-10 radix grid and its presentation:

* **`pure_integer_radix_grid.py`** (89 lines). The generator of a 256×256 grid over `n/d` for `n, d = 1..256`. It reduces each fraction by `g = gcd(n, d)`, removes factors 2 and 5 from `d'` to test base-10 exactness, computes `remainder = (n' × 10^k) mod d'`, formats the 12-digit delta string, maps `(remainder × 255) // (d' - 1)` to an intensity, writes `#FF{255-intensity:02X}00` and counts the remainder's binary ones as ECW. It has a default `precision_k=6` but its execution block uses `precision_k=12`. It imports only `math`, `json`, `csv`, has no float literal and no `float()` call, and is not run or imported by this round.
* **`radix_pngs_1.py`** (67 lines). The figure script for the coprime, exact-only and ECW layers. It imports `math`, `numpy` and `matplotlib`, has five float literals and uses `/ 255.0` and `[0, 1.0, 0]`; it reads a notebook-level `grid` variable that it does not define. It is not run; the four PNG figures are header-checked only.
* **`radix_grid_pure_int.json`.** The stored grid: 256 rows × 256 cells, each with `n`, `d`, `is_exact`, `remainder`, `delta_numerator`, `delta_denominator` (10^12), `delta_exact_string`, `intensity_0_to_255`, `hex_color` and `hamming_weight_ecw`.
* **`radix_grid_pure_int.csv`.** The colour table: header `n\d` followed by 1..256, 256 numbered rows of 256 hex colours.
* **`radix_grid_pure_int.html`.** One HTML table: 257 rows, 513 header cells and 65,536 colour cells, each with a background colour and a title giving `n`, `d`, exactness and delta.
* **`radix_grid_pure_int.xlsx`.** An Openpyxl-generated workbook with one sheet `Radix Grid`, dimension `A1:IW257`, 257 rows and 257 cells per row. Header and row labels are numeric; colour cells carry a style index into 255 solid fills, each written as `00RRGGBB`.
* **The two text notes.** `Pure Integer Radix Grid.txt` (91 lines) states the formula, the 8,333 exact-cell count, the vertical exact columns, diagonal voids, sub-harmonic lines and colour gradient. `Mathematical Application.txt` (18 lines by `splitlines`, 17 newline characters with no final newline) proposes an application to packing unit squares in a minimal square through coprime Pythagorean angles; this is an unsupported application claim, not a grid record.
* **The four PNGs.** `Screenshot_radix_grid_pure_int.png` (1350×967), `radix_coprimes_only.png` (2075×2100), `radix_exact_only.png` (2075×2100) and `radix_ecw_heatmap.png` (2212×1967), all 8-bit RGBA PNG headers.

**Taken this round, after exact verification:**

* the folder census and snapshot, with no supplied edit and no cache;
* the static properties of both supplied Python files, without running or importing either;
* all 65,536 JSON cells re-derived from the integer formula, including exactness, remainder, delta numerator/denominator/string, intensity floor, colour and ECW;
* the exact grid counts and finite document claims that match the grid — 8,333 exact cells, 57,203 noisy cells, 39,895 coprime cells, maximum ECW 7, the 21 smooth-denominator columns all exact, the diagonal all exact, the coprime diagonal only at `(1,1)`, the reduced-fraction colour classes constant and the `1/2` and `2` ratio lines all exact;
* across-format agreement: CSV colours, HTML colours and titles, and XLSX header/labels and style-to-fill colours;
* the controls and refusals: PNG pixels and figure rendering, `.DS_Store`, XLSX visual formatting and stored timestamps, the absent `#FFFF00` endpoint, qualitative "chaos/high-entropy" language, the squares-packing application, and the supplied scripts as code to execute.

**Left open and not taken:** the supplied Python scripts as absorbed package modules; the PNG images as re-derived pixels; Excel layout or metadata as a measurement; the qualitative entropy or geometric-packing interpretation.

## 2. The questions

* **Q1.** Does the supplied folder match its recorded census and digest without cache or edits, and what are its two Python files?
* **Q2.** Are all 65,536 stored JSON cells reproduced exactly from the integer formula, and do the finite counts and document claims match?
* **Q3.** Do the CSV, HTML and XLSX records agree cell for cell with the JSON grid, and are the unsupported figure, formatting and application claims refused?
* **Q4.** Can the GLM call one exact tool and one CLI command that report the verified facts first, mark the refused claims, and keep the supplied bytes unchanged?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **F1** | folder snapshot and hygiene | 13 files: 4 PNG, 2 Python, 2 text, 1 HTML, 1 JSON, 1 CSV, 1 XLSX plus `.DS_Store` 6,148 bytes; 2,822,374 bytes; SHA-256 `19454a1f...a634`; no cache; unchanged after the audit; no supplied byte edited; all four PNG headers are the recorded sizes |
| **F2** | supplied static files | both supplied Python files parse; `pure_integer_radix_grid.py` has 89 lines, imports `csv`, `json`, `math`, 0 float literals and 0 `float()` calls, default `precision_k=6` and executed `precision_k=12`; `radix_pngs_1.py` has 67 lines, imports `math`, `matplotlib`, `numpy`, 5 float literals, uses `/ 255.0` and `[0, 1.0, 0]` and refers to an undefined `grid`; the new module has 0 float sites, 0 inexact imports and imports no supplied module |
| **F3** | exact 256×256 grid | all 65,536 stored JSON cells equal the independently derived cell record on all ten fields: `n`, `d`, `is_exact`, `remainder`, `delta_numerator`, `delta_denominator` 10^12, `delta_exact_string`, `intensity_0_to_255`, `hex_color`, `hamming_weight_ecw`; exact 8,333, noisy 57,203, coprime 39,895, maximum ECW 7, ECW histogram `{0:8333, 1:10962, 2:15619, 3:15365, 4:9574, 5:4424, 6:1134, 7:125}`, 255 distinct hex colours, green 8,333, red 1,363, no `#FFFF00`, noisy intensity range 1..255 |
| **F4** | cross-format agreement | CSV has 257 rows × 257 columns with header `n\d` and 1..256 and every one of the 65,536 colours equals JSON; HTML has 257 rows, 513 header cells and 65,536 colour cells whose colour, `n`, `d`, exactness and delta all equal JSON; XLSX is a valid 9-member zip with sheet `Radix Grid`, dimension `A1:IW257`, 257 rows × 257 cells, header and row labels exact, 255 solid fill RGB values and every colour cell's style maps to the JSON hex colour |
| **F5** | finite document claims | the 8,333 exact count matches; all 21 smooth-denominator columns (1, 2, 4, 5, 8, 10, 16, 20, 25, 32, 40, 50, 64, 80, 100, 125, 128, 160, 200, 250, 256) are all exact; all 256 diagonal cells are exact and only `(1,1)` is coprime; all 128 cells with ratio `1/2` and all 128 with ratio `2` are exact; each reduced fraction class has one colour; the remainder is zero exactly for the 8,333 exact cells and non-zero for all 57,203 noisy cells (including noisy cells with `g > 1`); the `#FFFF00` endpoint is counted absent; qualitative entropy and the squares-packing application are refused |
| **F6** | controls and refusals | PNG pixels and figure rendering, `.DS_Store`, XLSX visual formatting and stored timestamps, qualitative chaos/entropy language, the squares-packing application and the supplied scripts as executable modules are refused; supplied scripts are not run; no held check and no Lean verification |
| **F7** | GLM surface and tests | `tool radix grid` with three English routes and `tools radix-grid` answer with marks F1–F8 first, text and JSON; `GLM.py -q "what is in radix grid"` exits 0 with marks `8/8`; focused tests pass |
| **F8** | records and manifests | the study manifest and Tier 0 report are current; `EXACT_ARITHMETIC_STUDY.md` folder register moves `radix_grid_pure_int/` from `named` to `taken`; `source_material/INTAKE.yaml` exact_arithmetic_study studies/evidence/next step agree; `WORK.yaml`, `STATUS.md` and `WHITEBOARD.md` record the round; no cache under `source_material/` |

## 4. Controls

* **Integer grid control.** Every cell is recomputed with `gcd`, division, modulo, integer floor division and bit counts only. A wrong reduction, wrong precision multiplier, wrong floor, wrong hex byte or wrong ECW fails the stored cell.
* **Cross-format control.** CSV, HTML and XLSX are parsed independently and compared with the JSON grid on all 65,536 cells rather than sampled. XLSX cell styles are resolved through its fill table; a wrong fill or row/column label fails the count.
* **Document control.** The finite numeric and structural claims of the notes are checked against the re-derived grid; the absent yellow endpoint and the undefined figure variable are recorded as defects, while qualitative entropy and the packing application are refused rather than proved.
* **Refusal control.** PNG bytes are header-checked only; `.DS_Store` and workbook metadata are counted, not interpreted; supplied scripts are neither imported nor run; the folder digest before and after the audit must agree and no cache file may appear.
* **Exactness and snapshot controls.** The new module is scanned for float sites and certain float divisions; the folder digest before and after the audit is compared; no supplied module is imported and no `__pycache__` is created.

## 5. Lean obligations

No Lean file is written this round. The finite integer claims are verified by execution; no Lean verification is claimed. The parent item's `ExactArithmetic.lean` and the owner's `scripts/rebuild_lean.sh` stay as they are.

## 6. What this round does not do

* It does not edit, rename, date or add a file under `source_material/`; it does not create `__pycache__` there; it does not import a supplied Python module.
* It does not rerun the supplied scripts, render or compare PNG pixels, open the workbook in a spreadsheet application, or retake any stored measurement.
* It does not run a held check, the corpus cache check/refresh/write/remeasure, a pinned take or a sign-off gate.
* It does not promote the qualitative "chaos/high-entropy" wording or the squares-packing application into a law or theorem.
* It does not claim Lean verification and does not change the item's *Lean written* stage or its `helps` disposition.

## 7. Files

* The supplied folder: `source_material/ToDo/exact_arithmetic_study/radix_grid_pure_int/` (read only).
* The audit module: `src/glm_universal/reasoning/radix_grid.py`.
* The GLM surface: `src/glm_universal/runtime/toolbox.py` (`tool radix grid` and English routes) and `src/glm_universal/tools.py` (`tools radix-grid`).
* The tests: `src/glm_universal/tests/test_radix_grid.py`; its row in `src/glm_universal/tests/README.md`; the literal module set in `src/glm_universal/tests/test_connected_machine.py`.
* The study: `studies/RADIX_GRID_STUDY.md` and its manifest `studies/RADIX_GRID_STUDY.yaml`.
* The register and records: `studies/EXACT_ARITHMETIC_STUDY.md` (folder `radix_grid_pure_int/` `named` to `taken` and manifest sync), `source_material/INTAKE.yaml` (`exact_arithmetic_study` studies, evidence and next step), `WORK.yaml`, `STATUS.md`, `WHITEBOARD.md`.

## 8. The measurement

Taken 21 December 2026 by `glm_universal.reasoning.radix_grid.audit`, ten focused tests in `tests/test_radix_grid.py`, `tools radix-grid` in text and `--json`, and `GLM.py -q "what is in radix grid"`.

**Folder and static defects.** The folder has 13 files and 2,822,374 bytes: 4 PNG, 2 Python, 2 text, 1 JSON, 1 CSV, 1 HTML and 1 XLSX plus `.DS_Store` (6,148 bytes), with SHA-256 `19454a1f02da307b57f26ecafa32bb39e55abc678b9ce3a0fd5428628d7fa634`. The four PNG headers are `1350 x 967`, `2075 x 2100`, `2075 x 2100` and `2212 x 1967`, all 8-bit RGBA; no cache file exists and the digest is unchanged after the audit. `pure_integer_radix_grid.py` (89 lines) imports `csv`, `json` and `math`, has 0 float literals, 0 `float()` calls and 0 true divisions, with default `precision_k=6` and executed `precision_k=12`. `radix_pngs_1.py` (67 lines) imports `math`, `matplotlib` and `numpy`, has 5 float literals, 0 `float()` calls, one float division by `255.0`, and loads `grid` without defining it; it is not run.

**Exact grid.** All 65,536 stored JSON cells equal the independently derived cell record on all ten fields: `n`, `d`, `is_exact`, `remainder`, `delta_numerator`, `delta_denominator` (10^12), `delta_exact_string`, `intensity_0_to_255`, `hex_color` and `hamming_weight_ecw`; 0 failures. The grid has 8,333 exact cells, 57,203 noisy cells, 39,895 coprime cells and maximum ECW 7, with ECW histogram `{0:8333, 1:10962, 2:15619, 3:15365, 4:9574, 5:4424, 6:1134, 7:125}`. There are 255 distinct hex colours: green 8,333, red 1,363, no `#FFFF00`, and noisy intensities from 1 to 255. The remainder is zero exactly on the 8,333 exact cells and non-zero on all 57,203 noisy cells, including 20,121 noisy cells with `g > 1`; 39,895 reduced-fraction classes each have one colour with 0 failures. For example `1/3` and `2/6` agree on every fraction-dependent field (`0.000000000001`, intensity 127, `#FF8000`, ECW 1).

**Cross-format records.** CSV has 257 rows by 257 columns with header `n\d` and 1..256 and all 65,536 colours equal the re-derived grid. HTML has one table, 257 rows, 513 header cells and 65,536 colour cells; all 65,536 matched colour, `n`, `d`, exactness and delta strings. XLSX is a valid 9-member zip with clean CRC, sheet `Radix Grid`, dimension `A1:IW257`, 257 rows of 257 cells, 257 fills (255 solid fills with 255 unique RGB values) and 256 cell styles; all 65,536 colour cells map through their style to the re-derived hex colour. The workbook application string and the stored created/modified timestamps are recorded only.

**Documents and refusals.** The 8,333 exact-cell claim matches the grid; all 21 smooth-denominator columns are all exact; all 256 diagonal cells are exact and only `(1,1)` is coprime; all 128 ratio-`1/2` and all 128 ratio-`2` cells are exact. The note has 91 lines and the application note has 18 `splitlines` lines (17 newline characters). The note's `#FFFF00` endpoint is absent from the grid (0 cells), and its qualitative chaos/high-entropy wording and the squares-packing application are refused; PNG pixels, `.DS_Store`, workbook visual formatting and timestamps and supplied-script execution are refused.

**Checks.** The new module has 0 float sites, no certain float divisions and no inexact or supplied import. `tool radix grid` with three English routes (`what is in radix grid`, `show radix grid audit`, `radix grid report`) and `tools radix-grid` answer with marks F1-F8 first; `GLM.py -q "what is in radix grid"` exits 0 with marks `8/8`; text and `--json` exit 0; 10 focused tests pass in 1.73 s. The study manifest, Tier 0 report, folder register (`radix_grid_pure_int/` `named` to `taken`) and records agree. The item `exact_arithmetic_study` stays at *Lean written*, no held check ran and no Lean verification is claimed.
