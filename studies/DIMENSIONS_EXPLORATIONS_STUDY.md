# The explorations folder — the 4096 one-bit extensions of the Golay code G23

## Tier 0 — the coarse read

**Question.** Does folder `explorations/` of the supplied `dimensions_aristotle` item hold a checkable exact claim about the 4096 one-bit extensions of the [23,12,7] Golay code G23: every extension code has minimum distance at least 7 and covering radius at most 4, the silent weight-4 error count and the coset-list profile of each of the 4096 codes match the stored `extension_family_output.txt`, and the four codes stored by the simulated-annealing search match the stored runs file?

**Verdict.** Not measured yet — this document pre-registers the folder read and its marks; §8 is written after the measurement.

**Deciding figure.** Not measured yet.

**Recomputed by.** `glm_universal.reasoning.coset_extensions.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 20 December 2026 by the intake round of Phase 407 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `dimensions_aristotle/explorations/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `dimensions_aristotle` is at *tested* in the intake ledger; its study [`DIMENSIONS_ARISTOTLE_STUDY.md`](DIMENSIONS_ARISTOTLE_STUDY.md) re-derived the sextet atlas and Lemma EIO in §8 and §9, and [`DIMENSIONS_CERTIFICATE_STUDY.md`](DIMENSIONS_CERTIFICATE_STUDY.md) took folder `phantom-hunt-certrep/`. The item's folder register still lists six unread folders: `Designed-Dimensions_fifth-sortie/`, `Designed-Dimensions_fourth-sortie/`, `explorations/`, `lattice_studies/`, `sortie3-package/` and `sortie6-package/`. This round reads `explorations/`, the smallest of them (4 files). It is a pre-registration written before the module of the round exists; §8 is written after the measurement.

The item is [`source_material/ToDo/dimensions_aristotle`](../source_material/ToDo/dimensions_aristotle) (kind: full study). The folder `explorations/` holds 4 files:

* `coset_list_search.c` (about 70 lines): a simulated-annealing search over binary linear [24,12] codes in systematic form `[I | A]`, minimising the maximum number of words of weight at most 4 in a coset; the cost is `mx * 1e9 + sum_s cnt[s]^3`, with an optional minimum-distance constraint; the header comment says all runs reported in `STUDY-REPORT.md` found best value 6 (the Golay value).
* `coset_list_search_runs.txt`: the recorded runs — 4 free seeds (`sa_free_1` to `sa_free_4`, each a best line with `maxlist 6`, `dmin 5`, `ss`, a 12-entry `A` matrix and a coset-count histogram) and 2 seeds with the constraint `d >= 7` (`sa_d7_5`, `sa_d7_6`, no output; the file says no feasible code was reached within the run).
* `extension_family.py`: an exploratory pure-Python script that takes the 4096 one-bit extensions of G23, `rows[i] = (g << i) | (((f >> i) & 1) << 23)`, computes for each mask `f` the coset-list profile of the weight-at-most-4 words and the count `silent` of weight-4 errors whose coset contains a word of weight at most 3, and prints one summary line per distinct outcome.
* `extension_family_output.txt`: the 8 stored summary lines: code count, cosets hit, max list, silent weight-4 count and the profile. The counts are 1, 23, 253, 1771, 1771, 253, 23, 1 (sum 4096); every line says `cosets hit 4096` and `max list 6`; the silent counts are 0, 2695, 3920, 4375, 4480, 4935, 6160, 8855; the profiles are three distinct shapes (`((1, 2325), (6, 1771))`, `((1, 785), (2, 1540), (5, 1540), (6, 231))` and `((1, 785), (2, 420), (3, 1120), (4, 1120), (5, 420), (6, 231))`, with the 645/560/1120/1120/560/91 shape shared by the two 1771 rows).

The folder is marked **EXPLORATORY (not formally verified)** in both source headers. No manifest or checksum file is supplied for it.

## 1. What the folder offers, and what is taken

The folder offers three checkable claims about the binary Golay code G23 and its one-bit extensions:

* **The G23 substrate** (`extension_family.py`): the 12 generator rows `g << i`, with `g = x^11 + x^9 + x^7 + x^6 + x^5 + x + 1` (bits 11, 9, 7, 6, 5, 1, 0; integer 2787). The script assumes G23 is the [23,12,7] perfect Golay code, that each mask `f` appends to each codeword the bit `parity(m & f)`, and that every one of the 4096 resulting [24,12] codes has minimum distance at least 7 and covering radius at most 4, so it ties with G24 on the binary symmetric channel (the quasi-perfect criterion quoted from a Lean lemma).
* **The extension-family table** (`extension_family_output.txt`): for every mask `f`, the distribution of weight-at-most-4 words over the 4096 cosets and the number of silent weight-4 errors. The script prints one line per distinct quadruple `(cosets hit, max list, silent, profile)`.
* **The annealing runs** (`coset_list_search.c`, `coset_list_search_runs.txt`): four stored `[I | A]` codes with their `maxlist`, `dmin`, third-power cost `ss` and coset-count histogram; two constrained runs with no output.

**What is taken this round** is the exact, checkable content: the G23 parameters rebuilt in integers; the extension codes checked for minimum distance and covering radius; the 8 rows of `extension_family_output.txt` reproduced by an independent exact enumeration over all 4096 masks; the silent count explained and checked against the number of weight-7 codewords; the four stored `A` codes re-costed exactly; and the structural controls (the all-ones mask gives G24, the zero mask gives G23 with a dead 24th coordinate, complement masks pair by `silent(f) + silent(f ^ 4095) = 8855`). If the claims hold, the audit goes on the answering path as an exact instrument.

**Left open (not taken):** the simulated-annealing search itself (it is random and run at a wall-clock budget; the two `d >= 7` runs store no output); the `STUDY-REPORT.md` named in the C comment (the report is not in this folder); any statement about [24,12] codes outside the 4096 one-bit extensions of G23; the quasi-perfect Lean criterion quoted from the item's Lean development (no Lean verification is claimed here).

## 2. The questions

* **Q1.** What does the folder actually contain, file by file, and what do the two scripts claim?
* **Q2.** Does the generator `g << i` rebuilt in integers give the [23,12,7] Golay code G23: 4096 codewords, minimum distance 7, the standard weight enumerator, the perfect 3-error-correcting sphere count, and a bijection on the low 12 bits?
* **Q3.** Do all 4096 one-bit extension codes have minimum distance at least 7 and covering radius at most 4? Which masks give distance 7 and which give distance 8?
* **Q4.** Does an independent exact enumeration over all 4096 masks reproduce every row of `extension_family_output.txt` exactly: the code counts, `cosets hit 4096`, `max list 6`, the silent counts and the profiles?
* **Q5.** Does the count of silent weight-4 errors equal `35` times the number of weight-7 codewords of the extension code, for every mask, and does the direct definition agree on samples?
* **Q6.** Do the four stored annealing codes reproduce their stored `dmin`, `maxlist`, `ss` and histogram exactly? Do the controls and perturbations separate: complement pairing, the two special masks, the four perturbed inputs and a second direct enumeration method?
* **Q7.** What of the folder is taken, refused or left open — in particular the annealing search, the two empty `d >= 7` runs and the `STUDY-REPORT.md` reference?
* **Q8.** Can the exact extension-family audit be reached by a tool and an English question, with focused tests, exact integer arithmetic, no float, no random numbers and no held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| H1 | the folder read | all 4 files of `explorations/` are classified by type and role, their byte sizes and SHA-256 hashes are recorded, `explorations/` moves from `unread` to `taken` in the `dimensions_aristotle` folder register, and supplied bytes are unchanged | pending |
| H2 | the G23 substrate | in integers only: `g = 2787` and rows `g << i` give 4096 codewords, minimum distance 7, weight enumerator `1 + 253 x^7 + 506 x^8 + 1288 x^11 + 1288 x^12 + 506 x^15 + 253 x^16 + x^23`, the perfect sphere count `4096 * 2048 = 2^23`, and a bijection `m -> cw[m] & 0xFFF` on the low 12 bits | pending |
| H3 | the 4096 extension codes | for every mask `f` in 0..4095, the code `C_f = {(cw[m], parity(m & f))}` has minimum distance at least 7, every one of the 4096 syndromes contains a word of weight at most 4 (covering radius at most 4), and the distance distribution is stated; `f = 4095` is G24 with its weight enumerator and `f = 0` is G23 with a dead 24th coordinate | pending |
| H4 | the stored table reproduced | an independent exact enumeration over all 4096 masks reproduces all 8 rows of `extension_family_output.txt`: code counts summing to 4096, `cosets hit 4096`, `max list 6`, the silent counts `0, 2695, 3920, 4375, 4480, 4935, 6160, 8855`, and the profiles, row for row | pending |
| H5 | the silent formula | `silent(f) = 35 * (# weight-7 codewords of C_f)` holds for all 4096 masks; the stored silent values give weight-7 counts `0, 77, 112, 125, 128, 141, 176, 253`; the direct definition (weight-4 vectors whose coset contains a word of weight at most 3) agrees with the formula on the control masks, and the combinatorial argument (only weight-7 codewords, 35 disjoint 3-subsets each) is stated | pending |
| H6 | the controls and the stored search codes | the four stored `A` codes in `coset_list_search_runs.txt` each reproduce exactly `maxlist 6`, `dmin 5`, `ss` and their coset-count histogram; complement pairing `silent(f) + silent(f ^ 4095) = 8855` with equal profile holds for all 4096 masks; at least four perturbations are refused (a changed generator coefficient fails the G23 parameters, a changed `A` entry fails the stored cost, a changed stored silent value fails the table check, a wrong distance or covering claim fails); a second direct syndrome enumeration agrees with the grouped method on the control masks | pending |
| H7 | what is taken, refused or left open | the folder's claims are classified in a table: the G23/G24 parameters, the 4096 extension table, the silent formula and the four stored codes' costs are taken; the simulated-annealing search itself, the two empty `d >= 7` runs, the missing `STUDY-REPORT.md` and any claim about [24,12] codes outside the extension family are named as not taken or left open | pending |
| H8 | available to the GLM | `reasoning/coset_extensions.py` holds the audit in integers only (no float, no random); `tool extension family` and its English routes answer with the marks first; `tools extension-family` answers on the command line; focused tests pass; the `dimensions_aristotle` record carries `glm_use` and the evidence; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | pending |

## 4. Controls

* **The two special masks.** `f = 0` gives G23 with the 24th coordinate dead; `f = 4095` (all ones) adds the overall parity bit and must give the extended Golay code G24 (minimum distance 8, weight enumerator `1 + 759 x^8 + 2576 x^12 + 759 x^16 + x^24`, silent weight-4 count 0). These two anchors are checked by hand before the sweep.
* **Complement pairing.** The map `f -> f ^ 4095` flips the extension bit of every odd-weight word, so the weight-7 codeword count of the extension code becomes `253 - n7`; therefore `silent(f) + silent(f ^ 4095)` must equal `8855 = 35 * 253` and the profile must stay the same. This is checked for all 4096 masks and is a control on the sweep itself.
* **A second enumeration method.** For the control masks `f = 0`, `1` and `4095`, the coset list counts are recomputed by the raw definition (loop over all 12,951 vectors of weight at most 4, reduce each by Gaussian elimination on the generator rows, count representatives) and compared with the grouped sweep.
* **Perturbed inputs refused.** A changed generator coefficient must fail the G23 parameters; an `A` entry changed in a stored runs line must fail the stored `ss` or histogram; a changed stored silent value must fail the table reproduction; a claimed minimum distance 8 for `f = 0` must be refused.
* **Exact cost re-run.** The four stored `A` matrices are re-costed from the stored `coset_list_search_runs.txt` text itself (not from numbers retyped into code), so the check cannot pass on a transcription error.

## 5. Lean obligations

No Lean file is written this round. The finite claims (the 4096 codewords and their weights, the 4096 extension codes, the coset counts, the four search codes) are exact integer statements verified by execution; no Lean verification is claimed. The Lean obligations L1–L5 of `DIMENSIONS_ARISTOTLE_STUDY.md` §5 remain the owner's build.

## 6. What this round does not do

* It does not run or re-run the simulated-annealing C search; the search is random and budgeted, and its two `d >= 7` runs have no stored output.
* It does not take the `STUDY-REPORT.md` quoted in the C comment as evidence; that report is not in this folder.
* It does not claim any statement about [24,12] codes outside the 4096 one-bit extensions of G23.
* It does not edit, rename or date anything under `source_material/`; the supplied folder stays byte as supplied.
* It does not read or run any other folder of `dimensions_aristotle`; it does not run any held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement; it does not claim Lean verification.

## 7. Files

* `source_material/ToDo/dimensions_aristotle/explorations/` — the folder read (4 files; byte as supplied).
* `studies/DIMENSIONS_EXPLORATIONS_STUDY.md` — this study; `studies/DIMENSIONS_EXPLORATIONS_STUDY.yaml` — its manifest.
* `studies/DIMENSIONS_ARISTOTLE_STUDY.md` — its folder register: `explorations/` moves from `unread` to `taken`.
* `src/glm_universal/reasoning/coset_extensions.py` — the exact extension-family audit and its marks.
* `src/glm_universal/runtime/toolbox.py` (`tool extension family`, its English routes), `src/glm_universal/tools.py` (`tools extension-family`).
* `src/glm_universal/constants.py` — the folder path constant `EXPLORATIONS_ITEM`.
* `src/glm_universal/tests/test_coset_extensions.py` — the focused tests; `src/glm_universal/tests/README.md` — its row.
* `source_material/INTAKE.yaml` — the `dimensions_aristotle` record: `glm_use`, evidence and next step.

## 8. The result

**Not measured yet.** The pre-registration is §1–§4; this section is written after the measurement and closes the round.
