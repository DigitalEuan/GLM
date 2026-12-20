# The third sortie — the exact-rational vertex refinement, 24 certificates, and the ledger/tag collision

## Tier 0 — the coarse read

**Question.** What does folder `sortie3-package/` of the supplied `dimensions_aristotle` item hold that the GLM can check exactly, and do its claims stand: the 24 stored rational certificates, the 76-row flight ledger and its repeated `R_d3` tag, the frontier and comparison tables, the gate logs, and the carried study shell around them?

**Verdict.** Not measured yet — this document pre-registers the folder read and its marks; §8 is written after the measurement.

**Deciding figure.** Not measured yet.

**Recomputed by.** `glm_universal.reasoning.sortie3_audit.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 20 December 2026 by the intake round of Phase 411 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `dimensions_aristotle/sortie3-package/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `dimensions_aristotle` is at *tested* in the intake ledger; [`DIMENSIONS_ARISTOTLE_STUDY.md`](DIMENSIONS_ARISTOTLE_STUDY.md) re-derived the sextet atlas and Lemma EIO; [`DIMENSIONS_CERTIFICATE_STUDY.md`](DIMENSIONS_CERTIFICATE_STUDY.md) took `phantom-hunt-certrep/`; [`DIMENSIONS_EXPLORATIONS_STUDY.md`](DIMENSIONS_EXPLORATIONS_STUDY.md) took `explorations/`; [`DIMENSIONS_SORTIE6_STUDY.md`](DIMENSIONS_SORTIE6_STUDY.md) took `sortie6-package/`; [`DIMENSIONS_SORTIE5_STUDY.md`](DIMENSIONS_SORTIE5_STUDY.md) took `Designed-Dimensions_fifth-sortie/`; [`DIMENSIONS_SORTIE4_STUDY.md`](DIMENSIONS_SORTIE4_STUDY.md) took `Designed-Dimensions_fourth-sortie/`. This round reads `sortie3-package/` (74 files, 946,346 bytes), the third sortie: the exact-rational vertex refinement (the W2 rung), 24 sortie-3 certificates, the 76-row ledger, the frontier table and the carried study shell. The fourth-sortie folder already carried a byte-identical copy of the sortie-3 report, ledger, frontier table and gate report, but had no `certs/sortie3/`; this folder supplies those certificates.

## 1. What the folder offers, and what is taken

**What is taken this round** is the exact, checkable content:

* the folder census, the 72-path `MANIFEST.txt` (present, absent and extra), the 71-entry full SHA-256 `CHECKSUMS.sha256` (present, matching, absent and extra), the source inventory (five sortie-3 modules against nine carried files), and the cross-folder byte comparison with the fourth-sortie copies;
* the source scan (float, clock, math and library sites; the 14 Python files; the six files that need absent libraries) and the claims of the report's W2 rung: exact rational vertex refinement after a float64 HiGHS scout, dyadic rounding of the exact vertex, and the docstring/report statement about mpmath on the gmpy2 backend;
* the 24 stored sortie-3 certificates verified exactly from their stored Laguerre and monomial data: the alternating Laguerre relation, `U(0) = 1`, `V(0) = V0 > 0`, the primal Sturm certificate, the dual certificate from exact gcd/Sturm root counts without a stored omega list, the leading-coefficient parity and odd degree, `bound_square = beta^d / V0^2`, the exact six-decimal rounded bound, `T_p = floor5(8*pi*beta)`, and the tag/bound match to the ledger; the two extra `R_d3_m11_b1.0` certified ledger bodies are verified too;
* the 76-row ledger: ok and failed counts, distinct tags and repeated tags, the repeated tag's certificate-file collision against the best ledger row, stage and engine counts, exact time total, failure reasons, the 26 tripwire fields against the report's wording, the three parity-law rows against the certifier, and the report's headline bounds and gain table;
* the 17-row frontier table and the carried comparison table against the certificates, ledger, README anchors and the report's corrected CE 2003 anchors; the gate logs (`gateE` smoke bound and tripwire, orchestrator gate verdicts, the frontier log header) and the carried `certification_report.txt` summary.

**Left open (not taken):** the LP flights and the conic cutting-plane run itself; every supplied module that needs numpy, scipy, mpmath or sympy; the full Gate A–E computations behind the carried gate logs; the `certification_report.txt` 60-check Golay run (its summary is read, not re-run); and any Lean verification.

## 2. The questions

* **Q1.** What does the folder hold, what do `MANIFEST.txt` and `CHECKSUMS.sha256` match on disk, which Python files are the sortie-3 modules, and how do the carried report, ledger, frontier table and gate report compare with the fourth-sortie copies?
* **Q2.** What does the source scan show about floats, clocks and absent libraries, and do the report's exact-vertex, dyadic and gmpy2/mpmath claims match the source and stored coefficients?
* **Q3.** Do all 24 stored sortie-3 certificates verify exactly, do the two extra certified duplicate rows verify, do their bounds round to the report and frontier table, and does each `T_p` equal `floor5(8*pi*beta)`?
* **Q4.** What does the 76-row ledger say: ok and failed counts, repeated tags, the certificate-file collision, stage and engine counts, time total, failure reasons, tripwire scope, the parity-law rows, and the report's headline claims?
* **Q5.** Do the frontier table, the carried comparison table, the README and report anchors, the gate smoke log and the carried certification report agree with the exact evidence, and where is the older table stale?
* **Q6.** Which claims are taken, refused or left open, where do prose, source and ledger disagree, and how does the folder let the GLM derive its own answers?
* **Q7.** Can the exact third-sortie audit be reached by a tool and an English question, with focused tests, exact arithmetic, no float and no held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| H1 | the folder read | all 74 files of `sortie3-package/` are classified by type and role; `MANIFEST.txt` (72 paths) and `CHECKSUMS.sha256` (71 full hashes) are compared with the disk; the 14 Python files split into 5 sortie-3 modules and 9 carried files; the four files byte-identical to the fourth-sortie copies and the missing `certs/sortie3/` there are recorded; `sortie3-package/` moves from `unread` to `taken`; supplied bytes are unchanged | pending |
| H2 | the source scan and W2 claims | the AST scan names float, clock, math and library sites across the 14 Python files; the files needing absent libraries are listed; no source imports gmpy2 or flint while the docstring says mpmath was confirmed on the gmpy2 backend; the `ph_conic.py` logic shows a float64 HiGHS scout, an exact rational active-vertex solve and a dyadic rounding of the target before certification; stored certificate coefficients are checked for dyadic denominators and the claim is qualified | pending |
| H3 | the 24 certificates and bounds | all 24 certificate files pass the exact checks (Laguerre relation, `U(0)=1`, `V0>0`, `certify_u`, independent dual double-root check with `nomega`, leading-coefficient parity, odd degree, bound square, exact six-decimal rounded bound, `T_p = floor5(8*pi*beta)`); all 26 ok ledger bodies verify; every certificate tag matches an ok ledger row and its bound matches; the report's headline bounds match the certificates except the documented `R_d3_m11` collision; the gain table arithmetic is checked | pending |
| H4 | the ledger, collision and report claims | all 76 rows are read: 26 ok, 50 failed, 70 distinct tags, 24 distinct ok tags; the repeated ok tag `R_d3_m11_b1.0` (3 rows) and the certified file holding the last attempt `0.301443` instead of the best ledger body `0.271386` are recorded; stages and engines counted; time total exact; failure reasons counted; 26 tripwire fields all `OK` and none on failed rows; the report's parity-law exhibit rows fail for LP/G-side reasons, not certifier parity rejection; the report's `51 + 21` plan, `0 violations`, wall and gain claims are compared with the ledger | pending |
| H5 | tables, logs and the carried report | the 17 frontier rows match the certificates/ledger or the gate smoke log; the CE 2003 anchors are the corrected ones; the carried comparison table is sortie-2 and stale in its published d=4/d=8 columns and sortie-2 bounds; the README anchors match the corrected values; the gateE smoke bound square rounds to `28.515043` with tripwire `OK`; the orchestrator log gives six true gate verdicts; the frontier log header says degrees 25-40 while the ladder is m=9..28 and has only the header; the carried certification report summary is 60 passed and 0 failed, read not re-run | pending |
| H6 | what is taken, refused or left open | the claims are classified in a table: folder census, manifest, exact certificates, ledger counts, frontier rows, logs and gate smoke taken; the `R_d3_m11` certificate-file collision, the parity-law exhibit wording, the all-attempt tripwire wording, the gmpy2/mpmath claim, the fully dyadic certificate wording and the stale comparison table refused or qualified; the LP flights, absent-library modules, full gate computations, carried 60-check run and Lean verification left open | pending |
| H7 | available to the GLM | `reasoning/sortie3_audit.py` holds the audit in integers, `Fraction` and exact strings only (no float); `tool sortie three` and its English routes answer with the marks first; `tools sortie-three` answers on the command line; focused tests pass; the `dimensions_aristotle` record carries `glm_use` and evidence; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | pending |
| H8 | the folder's value to the machine | the round states in study §8 how the exact certificate verifier, the independent dual root check, the ledger/tag collision detector and the table/claim cross-checks let the GLM work out its own answers instead of quoting a stored report | pending |

## 4. Controls

* **The certificate controls.** Each certificate is checked from its stored rational fields: `U = from_laguerre(U_laguerre, d/2 - 1)`; `V` is the alternating Laguerre transform; `U(0)=1`; `V(0)=V0>0`; `certify_u(U, T_p)`; the dual side is verified independently of any omega list by exact gcd and Sturm counts on `V` (distinct positive roots equal `nomega`, every positive root double, no positive root of higher multiplicity); `lc(V) = (-1)^m lc(U)` with odd `m`; `bound_square = beta^d / V0^2`; the six-decimal value is the exact rounded square root (and the floor is recorded); `T_p = floor5(8*pi*beta)` from a tight rational pi enclosure.
* **The ledger controls.** A failed row flipped to `ok: true` breaks the certified-tag/bound match; a changed certificate body or bound is refused by the same verifier that accepts the stored fields; the repeated tag must be detected and the best ledger body distinguished from the certificate file.
* **The table controls.** Every frontier row bound must equal the rounded best bound of its certificate or ledger body, except the gate smoke row which is checked from its log bound square; a changed frontier value is refused.
* **The log controls.** The gate smoke bound square is checked by integer square-root rounding and its tripwire by comparison with the achieved d=23 value `1/2`; the orchestrator verdicts are counted; the frontier header and README anchors are compared with the corrected values.
* **The perturbations.** Five perturbations are refused: changed Laguerre coefficient, changed `V` coefficient, changed `bound_square`, changed `nomega`, and a changed frontier-table value or flipped failed ledger row.

## 5. Lean obligations

No Lean file is written this round. The finite claims (polynomial identities, exact gcd/Sturm root counts, rational square-root rounding, ledger and table comparisons) are exact integer and rational statements verified by execution; no Lean verification is claimed. The Lean obligations L1–L5 of `DIMENSIONS_ARISTOTLE_STUDY.md` §5 remain the owner's build.

## 6. What this round does not do

* It does not run the LP flights, the conic cutting-plane search, the gate computations or any supplied module that needs numpy, scipy, mpmath or sympy.
* It does not claim a new packing bound or certificate; it audits the folder's exact claims and records where prose, source and ledger differ.
* It does not edit, rename or date anything under `source_material/`; the supplied folder stays byte as supplied, and no `__pycache__` is made there.
* It does not read other folders of `dimensions_aristotle` as sources beyond the byte-identity comparison with the fourth-sortie copies; it does not run any held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement.

## 7. Files

* `source_material/ToDo/dimensions_aristotle/sortie3-package/` — the folder read (74 files; byte as supplied).
* `studies/DIMENSIONS_SORTIE3_STUDY.md` — this study; `studies/DIMENSIONS_SORTIE3_STUDY.yaml` — its manifest.
* `studies/DIMENSIONS_ARISTOTLE_STUDY.md` — its folder register: `sortie3-package/` moves from `unread` to `taken`.
* `src/glm_universal/reasoning/sortie3_audit.py` — the exact third-sortie audit and its marks.
* `src/glm_universal/runtime/toolbox.py` (`tool sortie three`, its English routes), `src/glm_universal/tools.py` (`tools sortie-three`).
* `src/glm_universal/constants.py` — the folder path constant `SORTIE3_ITEM`.
* `src/glm_universal/tests/test_sortie3_audit.py` — the focused tests; `src/glm_universal/tests/README.md` — its row.
* `source_material/INTAKE.yaml` — the `dimensions_aristotle` record: `glm_use`, evidence and next step.

## 8. The result

Pending measurement. §8.1–§8.8 are written after the audit runs.
