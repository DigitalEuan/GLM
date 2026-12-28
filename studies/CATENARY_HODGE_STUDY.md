# The Hodge folder — the discrete Hodge conjecture, read exactly and its claims audited

## Tier 0 — the coarse read

**Question.** Does folder `hodge/` of the supplied `catenary_hodge_package` item — the TGIC_v2 discrete Hodge dynamics, the Literal Data Physics framework and the Discrete Hodge Conjecture — give the GLM exact and useful instruments, and do its finite claims hold on the tree's own Golay code?

**Verdict.** Taken as an exact audit on the GLM: the finite claims about the Golay code are counted exactly, the item's claims that do not hold are refused, and only the exact audit, the refusals and the controls go on the answering path; the Hodge conjecture and the UBP physical law are not taken.

**Deciding figure.** All eight marks H1–H8 met: XOR closure holds and AND closure of the 4,096-word Golay code is **115,648 / 16,777,216 = 1807 / 262144**; the 287,661 distinct octad pairs meet in **{0: 11,385, 2: 170,016, 4: 106,260}** with AND in the code only for the 11,385 disjoint pairs (`15/379`); the balanced pattern has **46,080 non-codewords** of 46,656 vectors; the covering radius is **4** with exact mean **3433/1024**; plain `NOISE = 0` aligns **2,048** codewords; and every one of the 4,096 codewords has syndrome energy **0**.

**Recomputed by.** `glm_universal.substrate.ghost_census.hodge_audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 28 December 2026 (T12: the tier-0 verdict is quoted in the body, so the stronger tier contract holds).*

**The answer, in short.** Taken as an exact audit on the GLM: the finite claims about the Golay code are counted exactly, the item's claims that do not hold are refused, and only the exact audit, the refusals and the controls go on the answering path; the Hodge conjecture and the UBP physical law are not taken.


*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 20 December 2026 by the intake round of Phase 405 (directives D13, D22 and D23): the pre-registration of the D23 folder read of `catenary_hodge_package/hodge/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `catenary_hodge_package` is at *tested* in the intake ledger; its study [`CATENARY_HODGE_PACKAGE_STUDY.md`](CATENARY_HODGE_PACKAGE_STUDY.md) took the ghost-state census from folder `01/` in §9 and §10, and [`CATENARY_DIMENSION_STUDY.md`](CATENARY_DIMENSION_STUDY.md) took folder `02/`. This round reads the last folder: `hodge/`, 95 files of a discrete Hodge analogy and Literal Data Physics. It is a pre-registration written before the module of the round exists; §8 is written after the measurement.

The item is [`source_material/ToDo/catenary_hodge_package`](../source_material/ToDo/catenary_hodge_package) (kind: full study). The folder `hodge/` holds 95 files: 31 Python, 20 JSON, 19 markdown, 11 text, 10 PNG, 1 TeX and 3 `.DS_Store`; six files are repeated between `hodge/` and `hodge/mimoclaw_workspace/hodge_study/`. One JSON file, `hodge/ubp_study_2026-07-20.json`, is 39 MB of saved workspace state, not a result of this study.

## 1. What the folder offers, and what is taken

The folder offers:

* **TGIC_v2 / TGIC_v3** — a toy "discrete Hodge" model with `HodgeType`, `CohomologyClass`, a normal connection, evolution primitives, a toy Kähler–Ricci flow, and the team's own "Discrete Hodge Conjecture" (DHC): does `NOISE = 0` imply that a 24-bit vector is a Golay codeword?
* **Literal Data Physics (LDP)** — the Golay code read as a physical system: mass = Hamming weight, charge = parity, energy = syndrome weight, collision = bitwise AND, fusion = OR, transfer = XOR, plus NRCI coherence, a BSC "data temperature", a "wall of isolation", a "dimensional phase transition" at 12–14, and `E = MC²` analogues.
* **Finite combinatorial claims** about the Golay code, its octads, the MOG columns, the Golay ladder, a ternary Golay code, the balanced pattern `(2,2,2,2,2,2)`, and the distance of random vectors to the code.
* **The UBP constants and physical fits** (`Y = π/(π²+2)`, `w`, `L`, the Hodge-diamond and Monster analogies, the temperature and refraction predictions). The item's own `02/analysis_proven_vs_fitted.md` and `02/handover.md` already classify these as constructed, fitted or analogy.

**What is taken this round** is not the Hodge conjecture itself and not the physical mapping as a law. It is the finite, checkable content: what the tree's own Golay code says about the intersection ring, the octads, the balanced pattern, the covering radius, the DHC alignment, the ladder/truncation claim, the ternary control, and the `E = MC²` table. Each claim is classified as **proved by exact count**, **refused**, or **analogy/fit**. The useful part, if it survives, goes on the answering path as an exact audit tool over the tree's own code.

**Left open (not taken as laws):** the Hodge conjecture; the TGIC_v2 cohomology game as a theorem about algebraic geometry; `Y`, `w`, `L`, `M`, `U_e` as physical constants; the Boltzmann temperature, BSC phonons, data gravity, the Monster/Hodge-number matches, and every physical prediction. These are recorded as toy or fitted material, not as findings of the GLM.

## 2. The questions

* **Q1.** What does the folder actually contain, file by file, and what is repeated or noise?
* **Q2.** Does the tree's Golay code satisfy the exact ring and octad claims: XOR closure, not AND closure, octad intersections, and the mass-defect bound?
* **Q3.** Does the "balanced pattern" `(2,2,2,2,2,2)` occur only in codewords, as the item's Theorem 7.6 says?
* **Q4.** What is the true distance of an arbitrary 24-bit vector to the nearest codeword, and is there a "wall" at 5–6 rather than the covering radius 4?
* **Q5.** Does the DHC forward direction hold for all 4,096 codewords under plain `NOISE = 0`, or only under the item's top-row-flip convention, and what is the real converse gap?
* **Q6.** Is the claimed phase transition at 12–14 dimensions a property of dimension, or of truncating a systematic code at an information set? Is the item's "ternary Golay [12,6,6]" the ternary Golay code?
* **Q7.** Does the `E = MC²` table hold for codewords under the paper's own definition of energy, and what is the status of the thermodynamic ratio?
* **Q8.** Can the exact audit be reached by a tool and an English question, with focused tests, exact arithmetic, no float and no held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| H1 | the folder read | all 95 files of `hodge/` are classified by type and role; the six repeated files, the 10 figures, the 39 MB workspace JSON and the 3 `.DS_Store` files are named; `hodge/` moves from `named` to `taken` in the item's folder register; supplied bytes are unchanged | met — all 95 files classified (31 Python, 20 JSON, 19 markdown, 11 text, 10 PNG, 1 TeX, 3 `.DS_Store`); the six repeated names (five identical Python pairs and `worklog.md`), the 10 figures, the 39 MB workspace JSON and the 3 `.DS_Store` files are named; `hodge/` moves to `taken`; supplied bytes unchanged (§8.1) |
| H2 | the intersection ring and octads | on the tree's `GOLAY`: XOR closed on all 4,096 codewords; AND closure over all ordered pairs is **115,648 / 16,777,216 = 1807 / 262144**; the 287,661 distinct octad pairs meet in **{0: 11,385, 2: 170,016, 4: 106,260}**; their AND is a codeword only for the 11,385 disjoint pairs (`15/379`); their mass defect is {12: 106,260, 14: 170,016, 16: 11,385}; the minimum over distinct nonzero codewords is 12, while the zero vector and equal pairs give 8 | met — XOR closed on 4,096 codewords; AND closure 115,648/16,777,216 = 1807/262144; distinct octad pairs 287,661 meeting in {0: 11,385, 2: 170,016, 4: 106,260} with AND in code only on 11,385 disjoint pairs (15/379); mass defect {12: 106,260, 14: 170,016, 16: 11,385}; minimum 12 over distinct nonzero codewords and 8 with zero or equal pairs (§8.2) |
| H3 | the balanced pattern | the number of 24-bit vectors whose six MOG columns all have weight 2 is **6⁶ = 46,656**; under the tree's MOG alignment **576** are codewords and **46,080** are not; the item's "no non-codeword has this pattern" is refused; its 66 is a count in its own frame, and its zero non-codeword count is a 5,000-draw sample fact | met — 6⁶ = 46,656 vectors; 576 codewords and 46,080 non-codewords under the tree MOG alignment; explicit non-codeword witness; the item theorem is refused (§8.3) |
| H4 | the covering radius | the 4,096 syndrome leaders have weights **{0: 1, 1: 24, 2: 276, 3: 2024, 4: 1771}**; over all 2²⁴ vectors the nearest-codeword distances are **{0: 4,096, 1: 98,304, 2: 1,130,496, 3: 8,290,304, 4: 7,254,016}**; the covering radius is **4** and the exact mean is **3433/1024**; the item's 5.57 from sampling 100 or 200 codewords is refused | met — leader weights {0: 1, 1: 24, 2: 276, 3: 2024, 4: 1771}; vector distances {0: 4,096, 1: 98,304, 2: 1,130,496, 3: 8,290,304, 4: 7,254,016}; radius 4; exact mean 3433/1024 (§8.4) |
| H5 | the DHC alignment convention and gap | under the tree's MOG, the codewords' six column parities are all even on 2,048 codewords and all odd on the other 2,048; plain `NOISE = 0` aligns **2,048**, the maximum any column frame can align, and the item's 4,096/4,096 forward direction uses a top-row flip in every column, not a coordinate permutation; the identity labelling aligns 128; the DHC converse fails (2,048 codewords and 260,096 ghosts on the tree frame; 128 and 262,016 under identity, recorded in `CATENARY_HODGE_PACKAGE_STUDY` §9 against the recorded digest; not re-taken here) | met — parities `000000` on 2,048 and `111111` on 2,048; plain `NOISE = 0` aligns 2,048 (maximum), top-row flip normalizes 4,096, identity 128; DHC converse fails in both frames (§8.5) |
| H6 | the ladder, the truncation and the ternary control | the [4,2,2] code has 16/16 ordered AND closure; a standard [8,4,4] extended Hamming code has **88/256**; the tree's [24,12,8] code has **1807/262144**; truncating the tree's code to the first 12 coordinates gives the full GF(2)¹² and closure 1.0, while a dependent 12-coordinate subset has 2,048 images and closure **65/128**, and the 14-coordinate prefix has closure **1057/4096**; so the 12–14 jump is an information-set artifact, and the item's paper table contradicts its own stored results (12D 0.008 against 1.0); the item's "ternary Golay" generator has 729 words of weights {0: 1, 3: 2, 4: 14, 5: 34, 6: 54, 7: 164, 8: 196, 9: 128, 10: 92, 11: 40, 12: 4}, minimum weight 3, so it is not the [12,6,6] code whose own weight enumerator is {0: 1, 6: 264, 9: 440, 12: 24} | met — closure 1 for [4,2,2], 11/32 for [8,4,4], 1807/262144 for tree Golay; information-set 12 closure 1, dependent 12 closure 65/128, 14-prefix 1057/4096; item paper table contradicts its stored 12D 1.0 / 14D 0.2465; ternary generator gives 729 words, minimum weight 3, not [12,6,6] (§8.6) |
| H7 | `E = MC²` and the thermodynamic reading | every one of the 4,096 codewords has syndrome weight **0**, so under the paper's own energy definition `E/(M C²) = 0` for codewords and the table's codeword rows (Mean E 4.12 / 6.04 / 7.96, ratios 1.11 / 1.08 / 1.07) are refused; the random ratio 1.07475 is one 2,000-vector sample with `C = 0.684` hard-coded, and the item's own `ldp_emc2_results.json` records static `E ≠ MC²`, information `E = MC` not `MC²`, dynamic `E ≠ MC²`; the Boltzmann fit is the item's own refused reading; none is taken as a law | met — all 4,096 codewords have syndrome energy 0; the table's codeword rows are refused; random ratio 1.07475 is one 2,000-vector sample with C = 0.684 hard-coded; the item's own results give static E ≠ MC², information E = MC, dynamic E ≠ MC²; Boltzmann fit refused by the item itself (§8.7) |
| H8 | available to the GLM | `substrate/ghost_census.py` holds the exact audit in integers and `Fraction` only (no float); `tool hodge audit` and two English openings answer with the marks first; `tools hodge-audit` answers on the command line; focused tests pass; no held check ran, no stored measurement was changed or retaken, and no Lean verification is claimed | met — `hodge_audit` in `substrate/ghost_census.py` uses integers and `Fraction` only; `tool hodge audit` with two English routes and CLI `tools hodge-audit` answer with marks M1–M6 (6/6) first; `test_hodge_audit.py` 12 passed in 7.59 s; `test_idle_parts.py` 18 passed in 10.60 s; no held check ran; no stored measurement was changed or retaken; no Lean verification is claimed (§8.8) |

## 4. Controls

* **The zero vector and equal pairs.** The item's mass-defect theorem is checked over all distinct codewords and with the zero vector and equal pairs included: those two cases give defect 8, so the theorem is true only for distinct nonzero codewords. Both readings are reported.
* **The item's own binary call / identity labelling.** The identity labelling of folder `01/` aligns 128 codewords and the tree's MOG 2,048; the top-row flip is shown to turn the 2,048 all-odd parities into all-even, so the 4,096 forward claim is a convention and not a frame.
* **The item's sample versus the exact count.** The balanced pattern is counted over all 2²⁴ vectors by `6⁶` (each column has `C(4,2) = 6` choices), not by a random sample; the covering radius is counted through the 4,096 coset leaders, not by sampling a subset of codewords.
* **The basis control for the ladder.** The same Golay code is truncated to an information set of 12 coordinates and to a dependent 12-subset; the closure changes from 1 to 65/128, so a 12–14 jump cannot be a dimension law.
* **The ternary control.** The item's `build_ternary_golay` matrix is run exactly and its weight enumerator compared with the [12,6,6] enumerator already tested in folder `01/`.
* **The `E = MC²` control.** Codeword syndrome energy is checked exactly as 0, and the stored random sample values are read from `ldp_emc2_results.json`; the paper's structured table is compared with the definition it cites.

## 5. Lean obligations

No Lean file is written this round. The finite claims are exact integer and `Fraction` statements verified by execution; no Lean verification is claimed. The four `Ghost*.lean` files of folder `01/` remain the owner's build (`CATENARY_HODGE_PACKAGE_STUDY` §5).

## 6. What this round does not do

* It does not try to solve the Hodge conjecture or turn the TGIC_v2 game into a theorem about algebraic geometry.
* It does not take the UBP constants, the physical mapping, the BSC temperature, the monster/Hodge-number matches or any fitted prediction as true.
* It does not edit, rename or date anything under `source_material/`; the supplied folder stays byte as supplied.
* It does not re-read folder `01/` or `02/`; it does not run any held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement; it does not claim Lean verification.

## 7. Files

* `source_material/ToDo/catenary_hodge_package/hodge/` — the folder read (95 files; byte as supplied).
* `studies/CATENARY_HODGE_STUDY.md` — this study; `studies/CATENARY_HODGE_STUDY.yaml` — its manifest.
* `studies/CATENARY_HODGE_PACKAGE_STUDY.md` — its folder register: `hodge/` moves from `named` to `taken`.
* `src/glm_universal/substrate/ghost_census.py` — the exact audit function and its marks.
* `src/glm_universal/runtime/toolbox.py` (`tool hodge audit`, two English openings), `src/glm_universal/tools.py` (`tools hodge-audit`).
* `src/glm_universal/tests/test_hodge_audit.py` — the focused tests; `src/glm_universal/tests/README.md` — its row.
* `source_material/INTAKE.yaml` — the `catenary_hodge_package` record: `glm_use`, evidence and next step.

## 8. The result

**Closed 20 December 2026 (Phase 405).** All eight marks H1–H8 are met. The exact audit lives in `glm_universal.substrate.ghost_census.hodge_audit`; `tool hodge audit` and the CLI `tools hodge-audit` print the six module marks M1–M6 before the figures. The verdict is narrow: the finite Golay counts, the refusals and the controls go on the answering path; the discrete Hodge conjecture as geometry and the Literal Data Physics laws do not.

### 8.1 The folder read (H1)

All 95 files are read and classified by role:

* **31 Python:** the TGIC_v2 toy dynamics (`tgic_v2.py`, `tgic_v2_framework.py`, `tgic_v2_solid.py`, `tgic_v2_push2.py`), the `tgic_v3.py` rewrite, the LDP modules (`ldp_framework.py`, `ldp_internal.py`, `ldp_investigation.py`, `ldp_mapping.py`, `ldp_nrci.py`, `refined_nrci.py`), the push drivers (`ubp_hodge_push5.py`…`ubp_hodge_push9.py`, `geometric_golay_machine_1.py`, `hodge_full_test.py`), the figure script (`generate_figures.py`), `ubp_unified_v5.py`, and the top-level probe/scratch scripts (`ubp_basis_aligner.py`, `ubp_gf4_hexacode.py`, `ubp_gf4_mog_hexacode.py`, `ubp_mog_hunter.py`, two `ubp_script_2026*.py`).
* **20 JSON:** the TGIC_v2 audit/result files and `hodge_conjecture_results.json`; the 39 MB `ubp_study_2026-07-20.json` saved workspace state; `mimoclaw_workspace/.openclaw/workspace-state.json`; the `ldp_*`, `push5_results.json`…`push9_results.json`, `hodge_full_test_results.json` and `ubp_unified_v5_results.json` outputs in `hodge_study/`.
* **19 markdown:** `ldp_paper.md`, `ldp_paper_v2.md`, `ldp_paper_v3.md`, `ldp_complete_mapping.md`, `ldp_investigation_report.md`, the five `push5_report.md`…`push9_report.md`, `ubp_unified_v5_report.md`, two `worklog.md`, and the six workspace prompt files (`AGENTS.md`, `HEARTBEAT.md`, `IDENTITY.md`, `SOUL.md`, `TOOLS.md`, `USER.md`).
* **11 text:** `GLM_01.txt`, `GLM_02.txt`, `Y.txt`, `feedback_1.txt`…`feedback_3.txt`, `hodge_probe_output.txt`, `tgic_v2_tests_1.txt`, `ubp_tests_2.txt`, `figures.txt`, `ubp_hodge_explanation.txt`.
* **10 PNG:** `fig1_phase_transition.png` … `fig10_mapping.png` in `hodge_study/`.
* **1 TeX:** `tgic_hodge.tex`; **3 `.DS_Store`**.

Six repeated names occur: five Python files are byte-identical pairs (`refined_nrci.py`, `tgic_v2.py`, `tgic_v2_framework.py`, `tgic_v2_push2.py`, `tgic_v2_solid.py`); `worklog.md` repeats at the root and in `hodge_study/` with different content; `.DS_Store` occurs three times. The 39 MB JSON is saved workspace state, not a result of this study. Folder `hodge/` moves from `named` to `taken` in the item's folder register. No supplied byte was changed.

### 8.2 Ring and octads (H2)

The tree's Golay code is XOR closed on all 4,096 codewords. Its AND closure over all 16,777,216 ordered codeword pairs is **115,648 = 1807/262144 ≈ 0.006893**. The 287,661 distinct octad pairs meet in **{0: 11,385, 2: 170,016, 4: 106,260}**; their AND is a codeword only for the 11,385 disjoint pairs, so the condition is `15/379 ≈ 0.039578`. Their union mass `|A| + |B| - |A AND B|` is **{12: 106,260, 14: 170,016, 16: 11,385}**; the minimum over distinct nonzero codewords is 12, while the zero vector or equal pairs give 8. Both readings are reported. The item's `0.0384` sample figure is close to the distinct-octad-pair rate `15/379`; the full ordered-codeword AND rate is `1807/262144`.

### 8.3 The balanced pattern (H3)

The pattern `(2,2,2,2,2,2)` has **6⁶ = 46,656** vectors. Under the tree's MOG alignment **576** are codewords and **46,080** are not. The item's theorem that only codewords have this pattern is refused; its 66 is a count in its own frame, and its zero non-codeword count is a 5,000-draw sample fact. The audit tests an explicit non-codeword witness, so the refusal is not only a count.

### 8.4 The covering radius (H4)

The 4,096 syndrome leaders have weights **{0: 1, 1: 24, 2: 276, 3: 2024, 4: 1771}** and the nearest-codeword distances over all 2²⁴ vectors are **{0: 4,096, 1: 98,304, 2: 1,130,496, 3: 8,290,304, 4: 7,254,016}**; the covering radius is **4** and the exact mean is **3433/1024 ≈ 3.3525**. The item's `5.57` from sampling 100 or 200 codewords is refused. The minimum distance 8 between codewords stays valid; it is a different quantity from the covering radius.

### 8.5 The DHC alignment and gap (H5)

Under the tree's MOG the six codeword column parities are `000000` on 2,048 codewords and `111111` on 2,048. Plain `NOISE = 0` aligns **2,048** codewords, the maximum any frame of six 4-bit columns can align, and the item's 4,096/4,096 forward direction uses a top-row flip in every column, not a coordinate permutation. The identity labelling aligns 128 codewords with 262,016 ghosts; the tree frame aligns 2,048 with 260,096 ghosts, so the DHC converse fails in both frames (recorded in `CATENARY_HODGE_PACKAGE_STUDY.md` §9 against the recorded digest and not retaken here). The item's push9 recorded only 4 codewords with zero syndrome under the tgic_v2 engine before tgic_v3 changed engine, so the paper's 4,096/4,096 figure mixes an alignment convention with an engine change.

### 8.6 Ladder, truncation and ternary control (H6)

Ordered AND closure is 16/16 = **1** for `[4,2,2]`, **88/256 = 11/32** for a standard `[8,4,4]` extended Hamming code, and **1807/262144** for the tree's `[24,12,8]` Golay code. The first 12 coordinates form an information set: all 2¹² words occur and closure is **1**. A dependent 12-subset `(0..10, 13)` has 2,048 images and closure **65/128**; the 14-coordinate prefix has closure **1057/4096**. The claimed 12–14 phase transition is therefore an information-set/truncation artifact, and the item's paper table contradicts its stored `ldp_investigation_results.json` (paper 12D 0.008 against stored 12D 1.0 and 14D 0.2465). The item's `build_ternary_golay` generator gives 729 words with weights `{0: 1, 3: 2, 4: 14, 5: 34, 6: 54, 7: 164, 8: 196, 9: 128, 10: 92, 11: 40, 12: 4}` and minimum weight **3**, so it is not the ternary Golay `[12,6,6]` code whose enumerator is `{0: 1, 6: 264, 9: 440, 12: 24}` (already tested in folder `01/`). The item's statements that DHC holds at 4D and 8D are sample readings over weight and F4 properties, not exhaustive `NOISE = 0` checks.

### 8.7 `E = MC²` and the thermodynamic reading (H7)

Every one of the 4,096 codewords has syndrome weight **0**, so under the paper's own energy definition every codeword row has `E/(M C²) = 0`. The table's codeword rows (Mean E 4.12 / 6.04 / 7.96 and ratios 1.11 / 1.08 / 1.07) are refused. The random ratio `1.07475` is one 2,000-vector sample with `C = 0.684` hard-coded; the item's own `ldp_emc2_results.json` records static `E ≠ MC²`, information `E = MC` (not `MC²`) and dynamic `E ≠ MC²`. The Boltzmann fit is the item's own refused reading. No thermodynamic law is taken; `c = 24` and `MC² = U_e/2` are definitions or arithmetic, not physics.

### 8.8 The instrument and checks (H8)

`hodge_audit` in `substrate/ghost_census.py` uses integers and `Fraction` only; the source scan finds no float site in the module. It returns the marks M1–M6 and the exact facts above without reading a stored measurement. `tool hodge audit` answers with the marks first and has two English routes (`what is the hodge audit of the golay code`, `is the golay code closed under and`); `tools hodge-audit` answers on the command line; both were seen to exit 0 with the figures above. `tests/test_hodge_audit.py` has 12 tests and passed in 7.59 s; `tests/test_idle_parts.py` passed 18 tests in 10.60 s. No held check ran; no stored measurement was retaken or changed; no Lean verification is claimed.

### 8.9 What is taken, refused and left open

| Item claim | Classification |
|---|---|
| XOR closed; AND closure `1807/262144`; octad intersections and mass-defect minimum 12 | proved by exact count (8 with zero or equal pairs) |
| balanced pattern has only codewords | refused: 46,080 of 46,656 are non-codewords |
| covering radius 5–6 and mean 5.57 | refused: radius 4, exact mean 3433/1024 |
| DHC forward 4,096/4,096 under plain `NOISE = 0` | refused as an alignment claim; plain 2,048 is maximal, top-row flip normalizes 4,096 |
| DHC converse | failed for both frames (2,048 / 260,096 and 128 / 262,016) |
| 12–14 phase transition as a dimension law | refused: information-set artifact (12-basis closure 1; dependent 12-subset 65/128; 14-prefix 1057/4096) |
| ternary Golay `[12,6,6]` | refused: item generator gives 729 words, minimum weight 3 |
| `E = MC²` codeword table | refused: all 4,096 codewords have syndrome energy 0; ratio sample is fitted |
| TGIC_v2 discrete Hodge conjecture as geometry | toy analogy, not a theorem and not solved or claimed here |
| UBP constants, Boltzmann temperature, Monster/Hodge-number matches | fitted or analogy, not taken |

**Taken on the answering path:** the exact finite audit `hodge_audit`, marks M1–M6, `tool hodge audit` with two English routes, `tools hodge-audit`, and 12 focused tests. **Left open:** the Hodge conjecture and Lean verification (no Lean file is written this round; the item's four `Ghost*.lean` files are statically checked and their build is the owner's).

The item stays at *tested* in the intake ledger. Its Lean check is deferred to the end of the line (20 December 2026, `intake lean-defer catenary_hodge_package` recorded `lean_deferred`): Lean is not installed here and the owner's `scripts/rebuild_lean.sh` has no build record yet, so `confirm-build` stays the closing step when the build arrives. No held check ran; the supplied bytes and every stored measurement are untouched.

*Last altered 20 December 2026 (Phase 406 pre-step: the item's Lean check is deferred to the end of the line; the four Ghost Lean files stay the owner's build and `confirm-build` closes them).*

*Last altered 20 December 2026 (Phase 405: the pre-registered Hodge folder read is closed; all eight marks H1–H8 are met, the exact audit is in `substrate/ghost_census.py`, and §8 records the taken and refused claims).*
