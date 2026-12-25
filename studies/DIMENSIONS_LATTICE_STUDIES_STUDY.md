# The lattice studies package — the GLM substrate record, 21 Lean files and the archive of earlier folders

## Tier 0 — the coarse read

**Question.** What does folder `lattice_studies/` of the supplied `dimensions_aristotle` item hold, which parts are new and which are archive copies, and do its claims stand: the `glm_package/` reference implementation and 12-test self-test, the 21 Lean files and theorem index, the five phase reports and experiments, the design-track tables, and the nested copies of the five earlier packing folders?

**Verdict.** The folder holds a GLM substrate package and a nested archive of earlier folders. The rebuilt reference objects agree exactly: 4096 codewords, leader census 1,24,276,2024,1771, table checksums 539488205 and 35560637, 1771 sextets, the 7-bit sender tag on every octad and every triggered coset, and soft radius 8 sharp. The 228 nested packing files match the five earlier taken folders byte for byte (each omits only `.DS_Store`), and the paper and design-track copies match as recorded. The static Lean audit finds 22 files, 5,453 lines, 280 theorem/lemma declarations, no `sorry`, `admit` or custom `axiom`, and all 115 backticked theorem-index names declared (112 theorem/lemma, 3 definitions). The design CSVs, JSON checks and M24 correction lines agree with their stored evidence. The gated-free log records `cert-wrong` 1 at 0, 1 and 2 dB across all words, and shows that the certificate proves a unique nearest codeword, not that the nearest one is the transmitted one without the noise-energy bound. Supplied self-tests, Lean build and experiments are left open; five perturbations are refused.

**Deciding figure.** All eight marks H1–H8 met, audit marks M1–M6 met 6/6 in 0.95 s: 598 files (11,707,829 bytes), 461 distinct hashes (84 duplicate groups, 137 extra); 228 nested packing files all match; 4096 codewords, leader census 1,24,276,2024,1771, checksums 539488205/35560637, 759 octad tags nonzero, 1771 triggered tags distinct, soft radius 8 sharp; 22 Lean files (21 GLM plus Main), 280 theorem/lemma, 0 `sorry`, 115 index names (112 theorem/lemma, 3 defs); design 4096 cosets and 1771 sextets, M24 244,823,040; 115 Python files with 2,765 sites (22 clean, 93 dirty); five perturbations refused.

**Recomputed by.** `glm_universal.reasoning.lattice_studies_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 20 December 2026 by the intake round of Phase 412 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `dimensions_aristotle/lattice_studies/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `dimensions_aristotle` is at *tested* in the intake ledger; [`DIMENSIONS_ARISTOTLE_STUDY.md`](DIMENSIONS_ARISTOTLE_STUDY.md) re-derived the sextet atlas and Lemma EIO; [`DIMENSIONS_CERTIFICATE_STUDY.md`](DIMENSIONS_CERTIFICATE_STUDY.md) took `phantom-hunt-certrep/`; [`DIMENSIONS_EXPLORATIONS_STUDY.md`](DIMENSIONS_EXPLORATIONS_STUDY.md) took `explorations/`; [`DIMENSIONS_SORTIE6_STUDY.md`](DIMENSIONS_SORTIE6_STUDY.md) took `sortie6-package/`; [`DIMENSIONS_SORTIE5_STUDY.md`](DIMENSIONS_SORTIE5_STUDY.md) took `Designed-Dimensions_fifth-sortie/`; [`DIMENSIONS_SORTIE4_STUDY.md`](DIMENSIONS_SORTIE4_STUDY.md) took `Designed-Dimensions_fourth-sortie/`; [`DIMENSIONS_SORTIE3_STUDY.md`](DIMENSIONS_SORTIE3_STUDY.md) took `sortie3-package/`. This round reads `lattice_studies/` (598 files, 11,707,829 bytes), the consolidated GLM substrate package: `glm_package/` (record, theorem index, reference implementation), `RequestProject/GLM/` (21 Lean files), five phase reports, 90 exploratory experiment files, and a nested `source_material/` archive containing earlier copies of the five packing folders, the paper and the design track.

## 1. What the folder offers, and what is taken

**What is taken this round** is the exact, checkable content:

* the folder census (598 files, 11,707,829 bytes, kinds, sizes), the SHA-256 duplicate map (461 distinct hashes, 84 duplicate groups, 137 extra files), the nested archive comparison against the five earlier taken folders and the paper/design-track folders, and the absence of `__pycache__` or edited supplied bytes;
* the `glm_package/` reference implementation rebuilt independently in integers and `Fraction`: the generator polynomial and masks read from the source, 4096 codewords, weight enumerator, syndrome leaders, 1771 sextets, candidate lists, the six-way and partial-mirror labels, the 7-bit sender tag on every octad and every triggered coset, batching bits, the two table checksums, and the soft-certificate radius, 7-flip example and sharp midpoint; the source scan and the 12 supplied self-tests read but not executed;
* the static Lean audit: 22 `.lean` files (21 in `RequestProject/GLM/` plus `Main.lean`), line and declaration counts, absence of `sorry`, `admit` and custom `axiom` declarations, `native_decide` count, the 21 layout names against the README, and every backticked name in `THEOREMS.md` against the Lean declarations;
* the reports and design-track tables: the five phase reports and `SOURCE-MATERIAL-AUDIT.md`, the corrected `M24` order and its lines in the protocol files, the five design-track CSV tables (4096 cosets, 1771 sextets, 80 claims, 16 hole candidates), the stored JSON check totals and headline counts, the HPSKL table log, the gated-free log, and the open-item relaxations summary;
* the experiments inventory (90 files) and the folder-wide Python source scan (115 Python files, float/clock/math/random sites, third-party and absent libraries, exact-core against soft/exploratory sections);
* five perturbations refused.

**Left open (not taken):** any Lean build or machine verification (Lean is absent; the build is the owner's); execution of the supplied C programs, Python LP/SDP scripts and Monte Carlo experiment (absent libraries or supplied binaries only); the 12 supplied package self-tests are read, not run; the `glm_package/` source is read as text and rebuilt independently, never imported from `source_material/`.

## 2. The questions

* **Q1.** What does the folder hold, how many distinct files and duplicate groups are there, and how do the nested archive copies compare byte for byte with the five earlier taken folders and the paper/design-track copies?
* **Q2.** Does the `glm_package/` reference implementation rebuild the Golay tables, sextets, labels, sender tag and soft certificate that its record and Lean index claim, and what do its source scan and 12 self-tests say?
* **Q3.** What does the static Lean audit show: file count, declarations, `sorry`/`admit`/`axiom`, `native_decide`, and the `THEOREMS.md` index against the actual declarations?
* **Q4.** Do the reports, design-track CSV and JSON tables, logs and correction lines agree with their stored evidence, and where do prose and evidence differ?
* **Q5.** What does the folder-wide source scan show about exact and soft/exploratory paths, which files need absent libraries, and what does the experiments README promise?
* **Q6.** Which claims are taken, qualified, refused or left open, and how does the folder let the GLM derive its own answers?
* **Q7.** Can the exact lattice-studies audit be reached by a tool and an English question, with focused tests, exact arithmetic, no float and no held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| H1 | the folder read and archive map | all 598 files of `lattice_studies/` are classified by kind, top area and role; the SHA-256 duplicate map (distinct hashes, duplicate groups, extra files) is built; the five nested packing copies are compared byte for byte with the earlier taken folders; the paper and design-track copies are compared; no supplied byte is changed and no `__pycache__` is present; `lattice_studies/` moves from `unread` to `taken` | met |
| H2 | the `glm_package/` reference implementation | the source constants are parsed; 4096 codewords, weight enumerator `1,759,2576,759,1`, syndrome cover, leader census `1,24,276,2024,1771`, 1771 triggered sextets, six candidate distances 8, six-way and partial-mirror labels, the 7-bit sender tag (all 759 octads nonzero, all 1771 triggered candidate tags distinct), batching bits `3,6,8,11,13`, table checksums `539488205` and `35560637`, and the exact soft certificate (7-flip example, sharp midpoint at radius 8) are rebuilt; the source scan confirms standard library only and exact core with float in the soft section; the 12 self-tests are counted and read, not run | met |
| H3 | the Lean static audit | 22 `.lean` files (21 GLM plus `Main.lean`) are classified; 0 `sorry`, 0 `admit`, 0 custom `axiom` declarations; total theorems/lemmas, defs and `native_decide` are counted; the 21 layout names match; every backticked identifier in `THEOREMS.md` resolves to a declaration and the three definition names are named; no Lean build or verification is claimed | met |
| H4 | reports, tables, logs and corrections | the five reports and the source audit are classified; `244,823,040 = 2^10*3^3*5*7*11*23` is checked and the corrected protocol lines carry it; the five design-track CSV tables are parsed and their exact structures counted; the stored JSON check totals and headline counts (4096, 1771, 43.2373%, 7254016, 10626, 77 orbits, 26/26 anchors, 22/22 mirror checks, 43 void checks) are compared; the HPSKL and gated-free logs and the open-item relaxation rows are read and their counts compared; the report omissions or caveats are recorded | met |
| H5 | experiments inventory and source scan | all 90 experiment files are classified; the 115 Python files are scanned for float, clock, math, random and third-party imports; the clean and dirty file counts, absent-library lists, the gmpy2/flint absence, and the `glm_package` soft-section float sites are recorded; the experiments README's exploratory and not-proved status is checked | met |
| H6 | what is taken, qualified, refused or left open | the claims are classified in a table: census, archive copies, rebuilt substrate objects, table checksums, Lean static counts, design-track counts, correction lines and logs taken; `Every name below is a theorem` in `THEOREMS.md` qualified for the three definitions; the certificate log's `cert-wrong` column recorded as unique-nearest evidence, not noise-free correctness; no Lean build, no supplied self-test run, no absent-library script, no held check and no Lean verification left open | met |
| H7 | available to the GLM | `reasoning/lattice_studies_audit.py` holds the audit in integers, `Fraction` and exact strings only (no float); `tool lattice studies` and its English routes answer with the marks first; `tools lattice-studies` answers on the command line; focused tests pass; the `dimensions_aristotle` record carries `glm_use` and evidence; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | met |
| H8 | the folder's value to the machine | study §8 states how the rebuilt substrate tables, sender tag and soft certificate, the static theorem index, the archive duplicate map and the cross-checked tables let the GLM work out the protocol facts and their limits instead of quoting a package README | met |

## 4. Controls

* **The code-table controls.** The generator polynomial and tag masks are read from the supplied source text; the rebuilt code and leader tables must match the two stored checksums and the weight enumerator; a changed checksum or a zero tag on an octad is refused.
* **The mirror and tag controls.** Every triggered sextet must hold six disjoint tetrads covering all 24 positions; every partial-list label must place the true error in a list of size at most `ceil(6/K)`; every six-candidate triggered list must have six distinct tags; a dropped tetrad or a changed tag mask is refused.
* **The soft controls.** The 7-flip example uses exact `Fraction(-1, 100)` values and must satisfy squared distance `< 8` with hard weight 7; the midpoint of 0 and the first octad must have squared distance exactly 8 and be refused by the strict certificate; a raised radius is refused.
* **The Lean index controls.** Every backticked identifier in `THEOREMS.md` must be declared in one of the 21 GLM files; the three non-theorem names are separated; a renamed declaration or missing index name is refused.
* **The archive and table controls.** The nested copies must match their earlier folders except for the missing `.DS_Store`; a changed copy hash is refused; the 4096-row coset table histogram and the 1771-row sextet partition must agree; a changed coset weight or sextet partition is refused.
* **The perturbations.** Five perturbations are refused: changed code-table checksum, zero tag on an octad, dropped sextet tetrad, raised certificate radius, and a changed coset leader weight.

## 5. Lean obligations

No Lean file is written this round. The finite claims (Golay tables, sextets, sender tags, exact soft distances, theorem index cross-check) are exact integer and rational statements verified by execution; no Lean verification is claimed. The 21 supplied Lean files are read statically; `lake build` remains the owner's or a later round's task.

## 6. What this round does not do

* It does not run `lake build`, any supplied C program, any supplied Python LP/SDP/Monte Carlo script, or any script that needs numpy, scipy, mpmath or sympy.
* It does not import any supplied Python module from `source_material/`; `glm_substrate.py` and its test are read as text and the protocol facts are rebuilt independently.
* It does not edit, rename or date anything under `source_material/`; the supplied folder stays byte as supplied, and no `__pycache__` is made there.
* It does not run any held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement.

## 7. Files

* `source_material/ToDo/dimensions_aristotle/lattice_studies/` — the folder read (598 files; byte as supplied).
* `studies/DIMENSIONS_LATTICE_STUDIES_STUDY.md` — this study; `studies/DIMENSIONS_LATTICE_STUDIES_STUDY.yaml` — its manifest.
* `studies/DIMENSIONS_ARISTOTLE_STUDY.md` — its folder register: `lattice_studies/` moves from `unread` to `taken`.
* `src/glm_universal/reasoning/lattice_studies_audit.py` — the exact lattice-studies audit and its marks.
* `src/glm_universal/runtime/toolbox.py` (`tool lattice studies`, its English routes), `src/glm_universal/tools.py` (`tools lattice-studies`).
* `src/glm_universal/constants.py` — the folder path constant `LATTICE_STUDIES_ITEM`.
* `src/glm_universal/tests/test_lattice_studies_audit.py` — the focused tests; `src/glm_universal/tests/README.md` — its row.
* `source_material/INTAKE.yaml` — the `dimensions_aristotle` record: `glm_use`, evidence and next step.

## 8. The result

All eight marks H1–H8 are met and the audit marks M1–M6 are met 6/6 in 0.95 s. The measurement is `glm_universal.reasoning.lattice_studies_audit.audit`.

### 8.1 The folder read, duplicates and archive map (H1)

The folder holds 598 files, 11,707,829 bytes. The top areas are `source_material/` 468 files, `experiments/` 90, `RequestProject/` 23, `reports/` 8, `glm_package/` 4 and root 5. The kinds are 197 JSON, 115 Python, 63 TeX, 59 log, 31 markdown, 27 text, 24 PNG, 22 Lean, 13 csv, 10 out, 8 jsonl, 7 C, 6 HTML, 5 with no extension (three ELF binaries and `.gitkeep`), 5 BibTeX, 3 SHA-256 files, and one each of toml, toc and aux. No `__pycache__` or `.pyc` file is present.

The SHA-256 map has 461 distinct hashes: 84 duplicate groups and 137 extra duplicate files, with group sizes 377 singletons, 52 pairs, 18 triples, 7 groups of four and 7 groups of five. The five nested packing folders hold 228 files (25, 73, 52, 43 and 35) and every one matches the earlier taken folder byte for byte; each earlier top-level folder has one more file, `.DS_Store`, so the nested copies omit only that file (the top folders hold 26, 74, 53, 44 and 36). The nested design-track copy has 33 files against 23 at the top: 21 common files are identical, 12 are nested only (`Void-Complex_Protocol_v1.1.md`, the census scripts and reproduction, and `census23/Void-Complex_Protocol_v1.2.md`), and 2 are top only (the two old v1 protocol files); no common file differs. The nested paper folder has 205 files: 198 consolidated files match all 198 of the top-level consolidated folder, which has one extra `.DS_Store` (199), and 7 supplementary files. `source_material/` holds 468 files and 10,696,428 bytes; `STUDY-OVERVIEW.md` is identical to the top copy and `HPSKL.txt` is 8,283 bytes. No supplied byte was edited.

### 8.2 The `glm_package` reference objects, rebuilt without importing (H2)

The supplied source constants parse as `N = 24`, `K = 12`, `GEN_POLY = 2787` and seven `TAG_MASKS`. The rebuilt tables match the supplied claims: 4096 distinct codewords with weight enumerator `1, 759, 2576, 759, 1`; every codeword has zero syndrome; the 12,951 masks of weight at most 4 cover all 4096 syndromes; the leader census is `1, 24, 276, 2024, 1771`; the leader-table checksum is `539488205` and the code checksum is `35560637` modulo 1,000,000,007, both equal to the stored test constants. Every one of the 1771 triggered syndromes has six disjoint weight-4 tetrads covering all 24 positions, and every pair of candidates is at distance 8. The partial-mirror labels place the true codeword in a list of at most `ceil(6/K)` for every triggered sextet, tetrad and `K = 1..6`. All 759 octads have a nonzero 7-bit tag; all 1771 triggered candidate lists have six distinct tags. The batch bit counts are `3, 6, 8, 11, 13` for 1–5 events, with exhaustive pack/unpack round-trips to four events.

The exact soft controls hold: the seven-flip vector with `-1/100` in seven positions and `+1` in 17 has hard weight 7 and squared distance `71407/10000 < 8`, so the strict certificate accepts it; the midpoint of codeword 0 and the first octad is at squared distance exactly 8 and is refused; flipping each tetrad of a triggered sextet changes the squared distance by exactly `4 * sum(|r_j|)` over the tetrad. The supplied implementation is standard library only (`__future__`, math, typing); its core is exact and its float literals (8) and four math calls lie in the soft section; the test file has 6 float literals, one math call and three `random.Random` constructions (`itertools`, math, random plus local `glm_substrate`), and 12 test functions. The test file says it is testing, not proof; it was read, not run.

### 8.3 The static Lean audit and theorem index (H3)

The 22 `.lean` files are the 21 listed in the layout plus `Main.lean`; they total 5,453 lines. There are 165 `theorem` and 115 `lemma` declarations (280 theorem/lemma), 81 `def`, one `abbrev` and one `structure`, 363 unique declaration names, and 36 `native_decide` uses. The files have zero `sorry`, zero `admit` and zero custom `axiom` declarations. The 21 layout names match the README, which states 21 files and no `sorry`. `THEOREMS.md` has 115 distinct backticked identifiers: all 115 are declared in the 21 GLM files, 112 are theorem/lemma names, and 3 are definitions (`qpBound`, `mirror5Code`, `leechLattice`). The sentence "Every name below is a theorem" is therefore qualified: all names are declared and the index is complete, but three name definitions. No Lean build was run and no Lean verification is claimed.

### 8.4 Reports, design tables, JSON checks and logs (H4)

The five phase reports (294, 312, 161, 225 and 341 lines) all carry the consolidation note pointing to `glm_package/README.md`. The order of `M24` factors as `2^10 * 3^3 * 5 * 7 * 11 * 23 = 244,823,040`; the old `311,351,040` is wrong. The protocol line 91 of v1.1 and line 95 of v1.2 now carry `|M₂₄| = 244,823,040` and quote the old value as the corrected erratum; the corrected §4 report records the phase-4 application. The older `SOURCE-MATERIAL-AUDIT.md` note that the protocol still gives the wrong value is stale, since the correction is present; its 482-file count describes the original upload, while the nested `source_material/` now holds 468 files.

The design-track CSVs parse to 80 claims, 1,771 clarification rows, 4,096 coset rows, 1,771 sextet rows and 16 hole candidates. The coset leader-weight histogram is `1, 24, 276, 2024, 1771`, the 4,096 syndromes run over 0..4095, every sextet row has six disjoint tetrads covering all 24 positions, the 1,771 weight-4 catalog syndromes equal the sextet syndrome set, and the clarification rows match the sextets by id, syndrome and leaders. The stored JSON agrees: 26/26 anchors, all three systems equal on 12,951 words, ambiguity histogram `1, 24, 276, 2024, 63756`, 1,771 ambiguous cases with six hypotheses and a 3-bit floor; 22/22 head-to-head checks pass; 22/22 mirror checks pass with negative space 1,771/4,096 = `43.2373%`, 7,254,016 = 4,096 * 1,771 words, 2,325 unique cosets (2,325 + 1,771 = 4,096, 9,523,200 words), 1,771 sextets, 10,626 tetrads and 77 orbits; 43/43 void-complex checks pass with group order 244,823,040 and 16 hole types; 3/3 census23 checks pass with 98,304 delivered mismatches and 0 corrected.

The HPSKL log's inner-product counts are `-32: 1, -16: 4600, -8: 47104, 0: 93150, 8: 47104, 16: 4600, 32: 1`, summing to 196,560; the ray overlaps are 4,600 at 1/2, 47,104 at 1/4 and 46,575 at 0 (plus the ray itself, 98,280); the GLM phase codebook has 2, 1,518 and 2,576 overlaps summing to 4,096. The gated-free log has 7 rows at 0–6 dB, with trigger rates 0.3108, 0.2407, 0.1597, 0.0867, 0.0352, 0.0101 and 0.0019; its `cert-cov` column runs 0.0010, 0.0058, 0.0285, 0.1091, 0.3081, 0.6098 and 0.8689, and its `cert-wrong` column is `1, 1, 1, 0, 0, 0, 0` (nonzero at 0, 1 and 2 dB). The report's table omits the `cert-wrong` column; the log counts wrong nearest-codeword certificates over all words, which is consistent with the theorem (a codeword inside radius 8 is the unique nearest) and shows that the certificate alone does not prove the nearest codeword is the transmitted one without the noise-energy bound. The relaxation summary has 8 LP rows, all feasible, and 18 SDP rows: 12 optimal, 4 optimal_inaccurate and 2 infeasible, both `L=5 dmin>=8`; the open cases remain feasible, which proves no exclusion and no existence. The open items stay open: 4 labels for some design, and 5 labels with distance at least 6 in general; the 4-bit partial-mirror fraction and 7-bit tag are checked above.

### 8.5 Experiments, folder-wide source scan and archive claims (H5)

The experiment folder holds 90 files: 42 log, 22 Python, 9 out, 7 C, 6 text, 3 ELF binaries (`experiments/design/awgn_ml`, `linear_tabu`, `nonlinear_sa`), and one `README.md`. The README states that the experiments are exploratory, not formally verified, and that the LP scripts use floating point and need numpy and scipy. Across all 115 Python files (91 under nested `source_material/`, 22 in `experiments/`, 2 in `glm_package/`), the scanner finds 1,646 float literals, 656 `float()` calls, 269 clock calls, 161 math calls, 0 `math.pi` calls and 33 random sites, 2,765 sites in total; 22 files are clean and 93 carry at least one site. Third-party import file counts are numpy 33, scipy 24, mpmath 26 and sympy 10; no file imports gmpy2 or flint. The two `glm_package` files are both dirty only through the soft section and the seeded test (8 float literals and 4 math calls in the implementation; 6 float literals, 1 math call and 3 `random.Random` constructions in the test).

### 8.6 What is taken, qualified, refused or left open (H6)

| folder claim | classification |
|---|---|
| 598 files, 11,707,829 bytes, 461 distinct hashes, 84 duplicate groups, 137 extra; 228 nested packing files match the taken folders; paper 198 + 7 and design-track 33 vs 23 | verified on disk; no supplied byte changed |
| 4096 Golay words, weight enumerator, leader census, checksums 539488205/35560637, 1771 sextets, partial labels, 7-bit tag, batching and soft radius 8 | rebuilt exactly without importing the supplied module; the 12 self-tests are read, not run |
| 22 Lean files, no `sorry`, no added axioms, 21-file layout | static counts verified: 0 `sorry`, 0 `admit`, 0 custom `axiom`, 280 theorem/lemma, 36 `native_decide`; build and Lean verification left to the owner |
| `THEOREMS.md` every name is a theorem | qualified: all 115 names are declared, 112 are theorem/lemma, 3 (`qpBound`, `mirror5Code`, `leechLattice`) are definitions |
| M24 order corrected in the protocol files | verified: lines 91 and 95 carry 244,823,040; the older audit note that it is still wrong is stale |
| design-track CSV/JSON counts and check totals | verified: 80 claims, 1771 clarification, 4096 cosets, 1771 sextets, 16 holes, 26/26 anchors, 22/22 head-to-head, 22/22 mirror, 43/43 void, 3/3 census23, group order 244,823,040 |
| HPSKL inner products and phase overlaps; relaxation rows | verified: 196,560 sum, ray counts 4600/47104/46575, phase counts 2/1518/2576, 8 LP feasible, 18 SDP (12 optimal, 4 inaccurate, 2 infeasible at 5 labels distance >=8) |
| gated-free `cert-wrong` column and report table | caveat recorded: values 1 at 0–2 dB over all words; the report table omits the column; the certificate gives unique nearest, and correctness needs the noise-energy bound |
| standard library only in `glm_package` | verified for imports; the soft section and seeded self-test carry floats and random, so the package is not float-free |
| experiments exploratory and LP scripts floating point | verified by README and scan; the C programs and absent-library scripts were not run |
| Lean build, supplied self-tests, experiments, 4-label mirror, 5-label distance >=6 | left open; no held check ran, no stored measurement changed, no Lean verification claimed |

Five perturbations are refused: changed table checksum, zero tag mask losing an octad tag, dropped tetrad from a sextet, raised certificate radius accepting the midpoint, and changed coset leader histogram.

### 8.7 The instrument and checks (H7)

`reasoning/lattice_studies_audit.py` reads the folder read-only and uses integers, `Fraction` and exact strings only; `exactness.module_float_sites` reports no float site. `tool lattice studies` answers with the six marks first and has three English routes (`show the lattice studies audit`, `what does the lattice studies package say`, `what is the glm substrate package`) and five topic routes (`glm`, `lean`, `reports`, `source`, `archive`); `tools lattice-studies` answers on the command line; both were seen to exit 0 with the figures above. `tests/test_lattice_studies_audit.py` has 10 tests and passed with the 18 idle-parts tests (28 passed). No held check ran; no stored measurement was retaken or changed; no Lean verification is claimed. The `dimensions_aristotle` record carries the `glm_use` pass and the Phase 412 evidence; the item stays at *tested*.

### 8.8 What the machine gains (H8)

This round gives the GLM an executable version of the package record instead of a README to quote. It rebuilds G24 from the supplied generator and tags, checks the two table checksums against the stored constants, rebuilds the 1,771 sextets, verifies that every partial-mirror label list contains the truth, proves the 7-bit tag separates every six-candidate triggered coset by checking all 759 octads, and checks the exact radius-8 certificate and its sharp midpoint. It reads the 21 Lean files statically, counts the declarations, checks that no `sorry` or custom `axiom` appears, and resolves every theorem-index name to a declaration, so the GLM can see both the proof surface and the three definition names. It maps the 228 nested archive files to the earlier taken folders and records the duplicate groups, so the 598-file folder is not mistaken for 598 new facts. It cross-checks the design-track tables, JSON check totals, M24 correction lines, HPSKL table, relaxation summary and the certificate caveat against the same sources. After this round the folder register has no row left at `unread`: the remaining rows are either taken or explicitly named (`Designed-Dimensions_consolidated/`, `RequestProject/`, `design-track/`). The next steps are the owner-side Lean build and the open mirror items, or a deliberate read of one of the named folders if the owner opens it.

*Last altered 20 December 2026 (Phase 412: the pre-registered lattice-studies folder read is closed; all eight marks H1–H8 are met, the exact audit is in `reasoning/lattice_studies_audit.py`, and §8 records the taken, qualified and left-open claims).*
