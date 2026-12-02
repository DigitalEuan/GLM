# Source-material audit — `Designed Dimensions` upload

Date of audit: 2026-10-11. Scope: every file in the uploaded tree (482 files outside the
Lean build directory). The aim was to decide what can be used as **source material** for
the Golay-substrate question, what has to be treated with care, and what is missing.

Evidence labels in this document:

* **[Lean]** — re-proved in Lean in this project (`RequestProject/GLM/*.lean`, builds with no
  `sorry`; the finite checks use `native_decide`).
* **[Re-run]** — the uploaded script was re-executed here, unmodified apart from its hard-coded
  output path, and the reported numbers were compared.
* **[Read]** — checked by reading and hand calculation only; not machine-checked.

---

## 1. Inventory and layout

| Location | What it is | Status |
|---|---|---|
| `STUDY-OVERVIEW.md` | Master record (v1.0, 350 lines): phases, threads A–D, conjecture ledger, error record, deliverable map | Main narrative entry point |
| `design-track/` | Main line: Golay benchmark, Sextet Mirror, head-to-head, void complex, ledger, claims CSV, MirrorSpec v1/v2, PriorArt v2, `census23/` (D5 paper) | **Primary source for the GLM question** |
| `Designed-Dimensions_consolidated/` | Consolidated edition: paper (55 pp), LaTeX sources, figures, Golay/Leech certifier, phantom-hunt certificates | Self-consistent: `CHECKSUMS.sha256` 198/198 OK |
| `sortie3-package/`, `sortie6-package/`, `Designed-Dimensions_fourth-sortie/`, `Designed-Dimensions_fifth-sortie/`, `phantom-hunt-certrep/` | Snapshots of the packing-bound track (W2) at successive stages | Archival; checksum files that are present all verify |
| Root-level `*.py`, `*_report.txt`, `*.pdf` | Copies of scripts and reports | Mostly byte-identical duplicates of `Designed-Dimensions_consolidated/` |
| `golay_benchmark.cpython-312.pyc`, `mirror_benchmark.cpython-312.pyc` | Compiled Python bytecode | Not source material; the `.py` sources are in `design-track/` |

## 2. Version and consistency findings

1. **The root `Designed-Dimensions_Study.pdf` is not the latest paper.** It is byte-identical to
   the sortie-III snapshot (49 pages). The other copies are 52 pp (fourth sortie), 55 pp
   (consolidated) and 56 pp (fifth and sixth sorties). `STUDY-OVERVIEW.md` describes the
   "final delivered state" as **52 pages, typesetting frozen**, which matches none of the
   most recent copies. Recommendation: name one copy as canonical (probably the consolidated
   55-pp edition, which has a checksum manifest) and delete or rename the others.
2. **Two different `Void-Complex_Protocol_v1.md` files** (in `design-track/` and in
   `design-track/census23/`), both named v1. The overview says the protocol was reissued as
   v1.1 and v1.2, so the file names no longer match their contents.
3. **Files listed in the overview's deliverable map that are not in the upload:**
   `DesignSpec_v1.pdf`, `PriorArt_Matrix_v1.pdf` (only v2 is present), `census_base.py`,
   `census_frames.py`, `census23_frames.json/.txt`, `Designed-Dimensions_landscape.png`,
   `sortie4_pinned_raster.csv`, `sortie4_flip_locus.csv`, `sortie4_summary.json`,
   `sortie5_table.csv`, and the `scripts/phantom-hunt` resume tree (`sortie6_rung.py`,
   `ph_sdp.py`, `route_a_repair.py`, …).
   Consequence: **the census correction (CP-ERRB / CP-PAR / CP-RE16: "all 16 classes are
   A₁²⁴ deep-hole vertices") cannot be reproduced from the upload.** The `void_complex.py` that
   *is* present is the pre-correction version (see §3).
4. **Methodology statement vs. the flagship certifier.** The overview's methodological constant
   is "no floats, no randomness, no numpy in certified paths". However
   `golay_leech_certify.py` (the "60/60 certified chain") imports `numpy` and uses
   `np.random.default_rng(20261005)`; its check "closed under XOR (100k random pairs)" is a
   **sampled** check, not an exhaustive one. The claim is true (the code is a linear span by
   construction, and closure is proved here — `GLM.add_mem_golayCode` **[Lean]**), but the
   description of how it was checked overstates. The script could not be re-run here because
   `numpy` is not installed in this environment.

## 3. Re-runs of the design-track scripts

| Script | Result here | Comparison with the delivered artefacts |
|---|---|---|
| `design-track/golay_benchmark.py` | **26/26 PASS** [Re-run] | Regenerated `coset_catalog.csv` and `clarification_costs.csv` are **byte-identical** to the delivered files |
| `design-track/mirror_benchmark.py` | **22/22 PASS** [Re-run] | — |
| `design-track/mirror_headtohead.py` | **22/22 PASS** [Re-run] | — |
| `design-track/void_complex.py` | **43/43 PASS** in ≈100 s [Re-run] | Still prints the AB vertex as "\|B\| = 25, match = None", which is the pre-correction (b-pool coefficient) behaviour the overview later withdrew as erratum CP-ERRB. The scripts holding the fix are missing (see §2.3) |

These scripts are pure-Python integer computations and they reproduce. In the claims below,
"[Re-run]" means only that the script still prints what the ledger says. It is not an
independent proof.

## 4. Claims about the Golay carrier, checked independently

| Claim in the source | Verdict | Evidence |
|---|---|---|
| \(\lvert G_{24}\rvert = 4096\); weight enumerator \(1, 759, 2576, 759, 1\); minimum distance 8; self-duality | Confirmed | `card_golayCode`, `golay_weight_enumerator`, `golay_min_weight`, `golayRow_dot_golayRow` **[Lean]** |
| Coset-leader census \(\{0{:}1, 1{:}24, 2{:}276, 3{:}2024, 4{:}1771\}\); covering radius 4 | Confirmed | `golayLeader_wt_count`, `golay_dist_le_four` **[Lean]** |
| 9,523,200 uniquely decodable words (\(=4096\cdot 2325\)) and 7,254,016 six-way ambiguous (\(=4096\cdot 1771\)); 43.2373 % | Confirmed, and **strengthened**: no 4096-word substrate of length 24 can do better, whatever its decoder (`negative_space_floor`) | **[Lean]** |
| "wt ≤ 3: the largest guaranteed unique-correction radius *for this fixed code*" | Confirmed, and **strengthened**: no 4096-word length-24 substrate with any decoder corrects all weight-4 corruptions (`no_substrate_corrects_all_weight4`) | **[Lean]** |
| Every weight-4 coset holds exactly 6 leaders, pairwise disjoint, together covering all 24 coordinates (sextets) | Confirmed | `card_golaySextet`, `golaySextet_disjoint`, `golaySextet_cover` **[Lean]** |
| CV-SPB correction: "G₂₄ is optimal, not perfect; slack \(4096/2325\)" | Confirmed. The optimality is now a theorem for the binary symmetric channel (`golay_optimal`) | **[Lean]** |
| Lemma EIO: parity questions along unions of tetrads/codewords carry zero information | Confirmed, in the general form: the parity of the error along any codeword is a function of the syndrome (`dot_golayEncode`, `codeword_parity_constant_on_coset`) | **[Lean]** |
| "Parity questions meet the ⌈log₂ 6⌉ = 3-bit information floor" | Correct **for G₂₄**: 6 labels are necessary and sufficient (`golay_side_info_needs_six`, `golay_side_info_six_suffice`). The floor for the *problem* is lower, though: any 4096-word length-24 design needs at least 4 labels (2 bits) (`side_info_floor_universal`). So "floor-met" holds relative to the code, not to every possible design | **[Lean]** |
| Arm B: 5 coordinate-membership queries, optimal within its family | Confirmed by a short argument: each "no" eliminates at most one tetrad, so 4 queries can leave 2 tetrads | [Read] |
| Perfectness identity \(4096\cdot 2048 = 2^{23}\) | True, but it is an identity for the *punctured* \([23,12,7]\) code. The D5 paper lists it among properties of the extended carrier, which is easy to misread | [Read] |

## 5. Packing-track (W2) items

Not re-audited in depth, because they do not bear on the substrate question. Spot checks by
hand [Read]: \(\Psi(8) \approx 5.015\) and \(\Psi(24) \approx 13.982\) bits follow from the stated
formula; \(\Delta(\Lambda_{23}) = V_{23}/2 \approx 0.0019053\) (centre density \(1/2\), since
\(\Lambda_{23}\) is the orthogonal complement of a norm-4 vector in the unimodular Leech
lattice) gives the stated riser \(\Delta_{24}/\Delta_{23} \approx 1.0127\).

## 6. How to use this folder as source material

* Treat `design-track/` and `STUDY-OVERVIEW.md` as the primary sources for the GLM question.
  The Golay facts in them are now backed by Lean proofs (table in §4).
* Use `Designed-Dimensions_consolidated/` as the canonical paper and packing archive. It is
  the only snapshot with a complete checksum manifest.
* Treat the void-complex "16 certified vertices" result (CP-RE16) as **unreproducible from
  this upload** until `census_base.py` / `census_frames.py` are supplied.
* Duplicates (root-level scripts and PDFs, sortie snapshots) carry no extra information and
  can be archived.

---

## 7. Addendum (phase 2, 2026-10-12): newly supplied files

The repository was reorganised in phase 2. Paths in §§1–6 above refer to the **original
upload layout**; `reports/REORGANISATION-LOG.md` maps every old path to its new location
(for example `design-track/` is now `source_material/design-track/`).

### 7.1 Files that were missing and are now present

| File (new location) | Fills gap | Used for |
|---|---|---|
| `source_material/design-track/DesignSpec_v1.pdf` | deliverable D1 (§2.3) | framing of phase 2: the system tuple \(S=(X,E,T,K,c,D)\), guarantees O1–O6. Mapped onto Lean results in `02-designed-substrate-study.md` §2 |
| `source_material/design-track/census/census_base.py`, `census_frames.py`, `void_load.py` | census scripts (§2.3) | re-run, see 7.2 |
| `source_material/design-track/census/census23_frames_log.txt` | status record of `census_frames.py` | compared with our re-run |
| `source_material/paper/supplementary/*` (cover page, `fig5_attacks.py`, `fig6_constants.py`, reports) | paper supplements | archived with the paper; packing track, not used for the substrate question |

Still not present: `PriorArt_Matrix_v1.pdf`, `Designed-Dimensions_landscape.png`, the sortie-4/5
CSV/JSON tables and the `scripts/phantom-hunt` resume tree. None of them bears on the
substrate question.

### 7.2 Census re-runs [Re-run]

* `census_base.py` (paths made configurable, logic unchanged): **3/3 checks PASS** in 147 s.
  It reproduces the corrected census CP-RE16: all 16 classes are \(A_1^{24}\) deep-hole
  vertices (`CP-C1: 16 rank-24 vertices, 16 diagram-matched`). The regenerated
  `census23_candidates.csv` agrees with the delivered `design-track/census23/census23_candidates.csv`
  except for a timing column. Outputs and console log:
  `source_material/design-track/census/reproduction/`. **§6's statement that CP-RE16 is
  unreproducible is therefore withdrawn.**
* `census_frames.py --types A2^12 --budget 1500`: `A2^12 OPEN after 1 ua trials (1907s)`,
  0 types certified. This matches the delivered status record, which lists the frame census
  as an open next rung.

### 7.3 New finding in `DesignSpec_v1.pdf`

§4 of the spec gives the order of the Mathieu group \(M_{24}\) as 311,351,040 ("a literature
value, not machine-checked here"). The correct order is
\(244{,}823{,}040 = 2^{10}\cdot3^3\cdot5\cdot7\cdot11\cdot23\). The `void_complex` material in
the same folder already uses the correct value. The spec's own claims do not depend on the
number.

### 7.4 Spec guarantees now proved in Lean

O1, O2, O3 (\(k\le7\)) and O4 (in the corruption-aware label model) are now Lean theorems; see
`02-designed-substrate-study.md` §2. O4 needs a caveat. If the 3-bit label has to be computed
by the sender from the codeword alone, without knowing the error, 3 bits is impossible for
\(G_{24}\): at least 86 labels are needed, and 7 bits suffice (`golay_tag_lower`,
`golay_tag_upper`).
