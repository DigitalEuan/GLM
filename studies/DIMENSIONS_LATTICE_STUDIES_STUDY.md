# The lattice studies package — the GLM substrate record, 21 Lean files and the archive of earlier folders

## Tier 0 — the coarse read

**Question.** What does folder `lattice_studies/` of the supplied `dimensions_aristotle` item hold, which parts are new and which are archive copies, and do its claims stand: the `glm_package/` reference implementation and 12-test self-test, the 21 Lean files and theorem index, the five phase reports and experiments, the design-track tables, and the nested copies of the five earlier packing folders?

**Verdict.** Pre-registered; not yet measured.

**Deciding figure.** Pre-registered before any module of the round exists; the exact audit figures follow in §8.

**Recomputed by.** `glm_universal.reasoning.lattice_studies_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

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

**Left open (not taken):** any Lean build or machine verification (Lean is absent; the build is the owner's); execution of the supplied C programs, Python LP/SDP scripts and Monte Carlo experiment (absent libraries or supplied binaries only); the 12 supplied `test_glm_substrate.py` tests are read, not run; the `glm_package/` source is read as text and rebuilt independently, never imported from `source_material/`.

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
| H1 | the folder read and archive map | all 598 files of `lattice_studies/` are classified by kind, top area and role; the SHA-256 duplicate map (distinct hashes, duplicate groups, extra files) is built; the five nested packing copies are compared byte for byte with the earlier taken folders; the paper and design-track copies are compared; no supplied byte is changed and no `__pycache__` is present; `lattice_studies/` moves from `unread` to `taken` | pending |
| H2 | the `glm_package/` reference implementation | the source constants are parsed; 4096 codewords, weight enumerator `1,759,2576,759,1`, syndrome cover, leader census `1,24,276,2024,1771`, 1771 triggered sextets, six candidate distances 8, six-way and partial-mirror labels, the 7-bit sender tag (all 759 octads nonzero, all 1771 triggered candidate tags distinct), batching bits `3,6,8,11,13`, table checksums `539488205` and `35560637`, and the exact soft certificate (7-flip example, sharp midpoint at radius 8) are rebuilt; the source scan confirms standard library only and exact core with float in the soft section; the 12 self-tests are counted and read, not run | pending |
| H3 | the Lean static audit | 22 `.lean` files (21 GLM plus `Main.lean`) are classified; 0 `sorry`, 0 `admit`, 0 custom `axiom` declarations; total theorems/lemmas, defs and `native_decide` are counted; the 21 layout names match; every backticked identifier in `THEOREMS.md` resolves to a declaration and the three definition names are named; no Lean build or verification is claimed | pending |
| H4 | reports, tables, logs and corrections | the five reports and the source audit are classified; `244,823,040 = 2^10*3^3*5*7*11*23` is checked and the corrected protocol lines carry it; the five design-track CSV tables are parsed and their exact structures counted; the stored JSON check totals and headline counts (4096, 1771, 43.2373%, 7254016, 10626, 77 orbits, 26/26 anchors, 22/22 mirror checks, 43 void checks) are compared; the HPSKL and gated-free logs and the open-item relaxation rows are read and their counts compared; the report omissions or caveats are recorded | pending |
| H5 | experiments inventory and source scan | all 90 experiment files are classified; the 115 Python files are scanned for float, clock, math, random and third-party imports; the clean and dirty file counts, absent-library lists, the gmpy2/flint absence, and the `glm_package` soft-section float sites are recorded; the experiments README's exploratory and not-proved status is checked | pending |
| H6 | what is taken, qualified, refused or left open | the claims are classified in a table: census, archive copies, rebuilt substrate objects, table checksums, Lean static counts, design-track counts, correction lines and logs taken; `Every name below is a theorem` in `THEOREMS.md` qualified for the three definitions; the certificate log's `cert-wrong` column recorded as unique-nearest evidence, not noise-free correctness; no Lean build, no supplied self-test run, no absent-library script, no held check and no Lean verification left open | pending |
| H7 | available to the GLM | `reasoning/lattice_studies_audit.py` holds the audit in integers, `Fraction` and exact strings only (no float); `tool lattice studies` and its English routes answer with the marks first; `tools lattice-studies` answers on the command line; focused tests pass; the `dimensions_aristotle` record carries `glm_use` and evidence; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | pending |
| H8 | the folder's value to the machine | study §8 states how the rebuilt substrate tables, sender tag and soft certificate, the static theorem index, the archive duplicate map and the cross-checked tables let the GLM work out the protocol facts and their limits instead of quoting a package README | pending |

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

The result is recorded after the audit and checks run. All eight marks H1–H8 are declared again in §3; §8 reports the taken, qualified, refused and left-open claims.
