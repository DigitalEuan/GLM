# Sparse chemistry P7 split: the 210 unresolved cells kept explicit

## Tier 0 — the coarse read

**Question.** Under owner direction D-010, which exact 210 (element, property) cells of the element register stay unresolved, and how is P7 split off as a deferred, low-priority data task that does not block absorption of `GLM_IMPROVEMENT_ROADMAP`?

**Verdict.** The exact 210 pairs are listed first in §1; all 210 are still empty in the element register and unresolved in the live completion view. P7 is recorded as a deferred, low-priority data task that waits on sources for those cells and does not block absorption of the roadmap document. The live view after the Phase 93 nested gate fills 1,344 of 1,652 cells (1,257 measured + 87 estimated), with 308 cells empty: the same 210 plus 98 nested-gate demotions (75 `covalent_radius_pm`, 23 `electron_affinity_eV`), all explicit; none is filled silently.

**Deciding figure.** 6 of 6 marks P1-P6 met: the exact 210 (element, property) pairs come first and split 100 inputs absent, 97 no admitted rule and 13 not derivable; all 210 are empty in the register and unresolved now; the live view reconciles 1,257 measured + 87 estimated = 1,344 filled and 308 empty = 210 + 98; P7 is deferred, low priority and non-blocking; `tool chemistry p7` answers; 6 tests pass.

**Recomputed by.** `glm_universal.reasoning.sparse_chemistry_p7.p7_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 336, owner direction D-010). Last altered 18 December 2026 (Phase 337 review): the default tool answer lists the 210 pairs before the summary, P1 checks `pairs_first_ok`, and P5/P6 read the real `tool_wired` and `exact_path_ok` checks.*

## 1. The exact 210 unresolved pairs, first

The six columns are the row number, the element symbol, the property field, its disposition and the source of the decision. The pair is the element symbol and the property field. The order is the element register's row order, then the field order of `element_completion.FIELDS`. The 210 rows are the exact list D-010 asks for; no other cell is in this list.

| # | element | property | disposition |
|---|---|---|---|
| 1 | He | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 2 | He | `electron_affinity_eV` | `inputs_absent` |
| 3 | Be | `electron_affinity_eV` | `inputs_absent` |
| 4 | C | `year_discovered` | `not_derivable` |
| 5 | Ne | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 6 | Ne | `electron_affinity_eV` | `inputs_absent` |
| 7 | Mg | `electron_affinity_eV` | `inputs_absent` |
| 8 | Al | `year_discovered` | `not_derivable` |
| 9 | S | `year_discovered` | `not_derivable` |
| 10 | Ar | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 11 | Ar | `electron_affinity_eV` | `inputs_absent` |
| 12 | Ca | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 13 | Ca | `electron_affinity_eV` | `inputs_absent` |
| 14 | Ca | `year_discovered` | `not_derivable` |
| 15 | Sc | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 16 | Ti | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 17 | V | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 18 | Cr | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 19 | Mn | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 20 | Fe | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 21 | Fe | `year_discovered` | `not_derivable` |
| 22 | Co | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 23 | Ni | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 24 | Cu | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 25 | Cu | `year_discovered` | `not_derivable` |
| 26 | Zn | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 27 | Zn | `electron_affinity_eV` | `inputs_absent` |
| 28 | Ga | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 29 | As | `year_discovered` | `not_derivable` |
| 30 | Kr | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 31 | Kr | `electron_affinity_eV` | `inputs_absent` |
| 32 | Rb | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 33 | Sr | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 34 | Sr | `electron_affinity_eV` | `inputs_absent` |
| 35 | Y | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 36 | Zr | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 37 | Nb | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 38 | Mo | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 39 | Tc | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 40 | Ru | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 41 | Rh | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 42 | Pd | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 43 | Ag | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 44 | Ag | `year_discovered` | `not_derivable` |
| 45 | Cd | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 46 | Cd | `electron_affinity_eV` | `inputs_absent` |
| 47 | In | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 48 | Sn | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 49 | Sn | `year_discovered` | `not_derivable` |
| 50 | Sb | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 51 | Sb | `year_discovered` | `not_derivable` |
| 52 | Te | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 53 | Xe | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 54 | Xe | `electron_affinity_eV` | `inputs_absent` |
| 55 | Cs | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 56 | Ba | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 57 | Ba | `electron_affinity_eV` | `inputs_absent` |
| 58 | La | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 59 | Ce | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 60 | Pr | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 61 | Nd | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 62 | Pm | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 63 | Sm | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 64 | Eu | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 65 | Gd | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 66 | Tb | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 67 | Dy | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 68 | Ho | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 69 | Er | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 70 | Tm | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 71 | Yb | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 72 | Lu | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 73 | Hf | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 74 | Ta | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 75 | W | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 76 | Re | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 77 | Os | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 78 | Ir | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 79 | Pt | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 80 | Au | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 81 | Au | `year_discovered` | `not_derivable` |
| 82 | Hg | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 83 | Hg | `electron_affinity_eV` | `inputs_absent` |
| 84 | Hg | `year_discovered` | `not_derivable` |
| 85 | Tl | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 86 | Pb | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 87 | Pb | `year_discovered` | `not_derivable` |
| 88 | Bi | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 89 | Po | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 90 | At | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 91 | Rn | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 92 | Rn | `electron_affinity_eV` | `inputs_absent` |
| 93 | Fr | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 94 | Ra | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 95 | Ra | `electron_affinity_eV` | `inputs_absent` |
| 96 | Ac | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 97 | Ac | `electron_affinity_eV` | `inputs_absent` |
| 98 | Th | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 99 | Th | `electron_affinity_eV` | `inputs_absent` |
| 100 | Pa | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 101 | Pa | `electron_affinity_eV` | `inputs_absent` |
| 102 | Pa | `boiling_point_K` | `inputs_absent` |
| 103 | U | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 104 | U | `electron_affinity_eV` | `inputs_absent` |
| 105 | Np | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 106 | Np | `electron_affinity_eV` | `inputs_absent` |
| 107 | Pu | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 108 | Pu | `electron_affinity_eV` | `inputs_absent` |
| 109 | Am | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 110 | Am | `electron_affinity_eV` | `inputs_absent` |
| 111 | Cm | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 112 | Cm | `electron_affinity_eV` | `inputs_absent` |
| 113 | Bk | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 114 | Bk | `electron_affinity_eV` | `inputs_absent` |
| 115 | Bk | `boiling_point_K` | `inputs_absent` |
| 116 | Cf | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 117 | Cf | `electron_affinity_eV` | `inputs_absent` |
| 118 | Cf | `boiling_point_K` | `inputs_absent` |
| 119 | Cf | `density_g_per_cm3` | `inputs_absent` |
| 120 | Es | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 121 | Es | `electron_affinity_eV` | `inputs_absent` |
| 122 | Es | `boiling_point_K` | `inputs_absent` |
| 123 | Es | `density_g_per_cm3` | `inputs_absent` |
| 124 | Fm | `atomic_radius_pm` | `inputs_absent` |
| 125 | Fm | `covalent_radius_pm` | `inputs_absent` |
| 126 | Fm | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 127 | Fm | `electron_affinity_eV` | `inputs_absent` |
| 128 | Fm | `boiling_point_K` | `inputs_absent` |
| 129 | Fm | `density_g_per_cm3` | `inputs_absent` |
| 130 | Md | `atomic_radius_pm` | `inputs_absent` |
| 131 | Md | `covalent_radius_pm` | `inputs_absent` |
| 132 | Md | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 133 | Md | `electron_affinity_eV` | `inputs_absent` |
| 134 | Md | `boiling_point_K` | `inputs_absent` |
| 135 | Md | `density_g_per_cm3` | `inputs_absent` |
| 136 | No | `atomic_radius_pm` | `inputs_absent` |
| 137 | No | `covalent_radius_pm` | `inputs_absent` |
| 138 | No | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 139 | No | `electron_affinity_eV` | `inputs_absent` |
| 140 | No | `boiling_point_K` | `inputs_absent` |
| 141 | No | `density_g_per_cm3` | `inputs_absent` |
| 142 | Lr | `atomic_radius_pm` | `inputs_absent` |
| 143 | Lr | `covalent_radius_pm` | `inputs_absent` |
| 144 | Lr | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 145 | Lr | `ionization_energy_eV` | `inputs_absent` |
| 146 | Lr | `electron_affinity_eV` | `inputs_absent` |
| 147 | Lr | `boiling_point_K` | `inputs_absent` |
| 148 | Lr | `density_g_per_cm3` | `inputs_absent` |
| 149 | Rf | `electronegativity_pauling` | `inputs_absent` |
| 150 | Rf | `atomic_radius_pm` | `inputs_absent` |
| 151 | Rf | `covalent_radius_pm` | `inputs_absent` |
| 152 | Rf | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 153 | Db | `electronegativity_pauling` | `inputs_absent` |
| 154 | Db | `atomic_radius_pm` | `inputs_absent` |
| 155 | Db | `covalent_radius_pm` | `inputs_absent` |
| 156 | Db | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 157 | Sg | `electronegativity_pauling` | `inputs_absent` |
| 158 | Sg | `atomic_radius_pm` | `inputs_absent` |
| 159 | Sg | `covalent_radius_pm` | `inputs_absent` |
| 160 | Sg | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 161 | Bh | `electronegativity_pauling` | `inputs_absent` |
| 162 | Bh | `atomic_radius_pm` | `inputs_absent` |
| 163 | Bh | `covalent_radius_pm` | `inputs_absent` |
| 164 | Bh | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 165 | Hs | `electronegativity_pauling` | `inputs_absent` |
| 166 | Hs | `atomic_radius_pm` | `inputs_absent` |
| 167 | Hs | `covalent_radius_pm` | `inputs_absent` |
| 168 | Hs | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 169 | Mt | `electronegativity_pauling` | `inputs_absent` |
| 170 | Mt | `atomic_radius_pm` | `inputs_absent` |
| 171 | Mt | `covalent_radius_pm` | `inputs_absent` |
| 172 | Mt | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 173 | Ds | `electronegativity_pauling` | `inputs_absent` |
| 174 | Ds | `atomic_radius_pm` | `inputs_absent` |
| 175 | Ds | `covalent_radius_pm` | `inputs_absent` |
| 176 | Ds | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 177 | Rg | `electronegativity_pauling` | `inputs_absent` |
| 178 | Rg | `atomic_radius_pm` | `inputs_absent` |
| 179 | Rg | `covalent_radius_pm` | `inputs_absent` |
| 180 | Rg | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 181 | Cn | `electronegativity_pauling` | `inputs_absent` |
| 182 | Cn | `atomic_radius_pm` | `inputs_absent` |
| 183 | Cn | `covalent_radius_pm` | `inputs_absent` |
| 184 | Cn | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 185 | Cn | `electron_affinity_eV` | `inputs_absent` |
| 186 | Nh | `electronegativity_pauling` | `inputs_absent` |
| 187 | Nh | `atomic_radius_pm` | `inputs_absent` |
| 188 | Nh | `covalent_radius_pm` | `inputs_absent` |
| 189 | Nh | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 190 | Fl | `electronegativity_pauling` | `inputs_absent` |
| 191 | Fl | `atomic_radius_pm` | `inputs_absent` |
| 192 | Fl | `covalent_radius_pm` | `inputs_absent` |
| 193 | Fl | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 194 | Mc | `electronegativity_pauling` | `inputs_absent` |
| 195 | Mc | `atomic_radius_pm` | `inputs_absent` |
| 196 | Mc | `covalent_radius_pm` | `inputs_absent` |
| 197 | Mc | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 198 | Lv | `electronegativity_pauling` | `inputs_absent` |
| 199 | Lv | `atomic_radius_pm` | `inputs_absent` |
| 200 | Lv | `covalent_radius_pm` | `inputs_absent` |
| 201 | Lv | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 202 | Ts | `electronegativity_pauling` | `inputs_absent` |
| 203 | Ts | `atomic_radius_pm` | `inputs_absent` |
| 204 | Ts | `covalent_radius_pm` | `inputs_absent` |
| 205 | Ts | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 206 | Og | `electronegativity_pauling` | `inputs_absent` |
| 207 | Og | `atomic_radius_pm` | `inputs_absent` |
| 208 | Og | `covalent_radius_pm` | `inputs_absent` |
| 209 | Og | `homonuclear_bde_kJ_per_mol` | `no_admitted_rule` |
| 210 | Og | `electron_affinity_eV` | `inputs_absent` |

Counts: `inputs_absent` 100, `no_admitted_rule` 97, `not_derivable` 13; total 210, all unique.

## 2. What D-010 takes

Owner direction D-010 (17 December 2026) says: preserve the 210 unresolved cells as explicitly unresolved; split P7 off as a deferred, low-priority data task so it does not block absorption of the roadmap document; give the exact list of 210 (element, property) pairs first. This study and `reasoning/sparse_chemistry_p7.py` do that.

The 210 are the cells left unresolved by `ELEMENT_COMPLETION_STUDY` after its first-gate rules fill 185 of the 395 empty cells: 100 cells lack the input an admitted first-gate rule needs (`inputs_absent`), 97 are the `homonuclear_bde_kJ_per_mol` cells whose best rule failed the gate (`no_admitted_rule`), and 13 are the `year_discovered` cells no rule over the register could reach (`not_derivable`). The old study's deciding figure is 1,257 measured → 1,442 filled of 1,652, leaving those 210.

## 3. Reconciliation with the live completion view

The live `element_completion.element_completion_report()` applies Phase 93's nested gate. It admits 8 rules: the covalent-radius rule is demoted and the electron-affinity rule is narrowed to the main group. The live completed view is therefore 1,257 measured + 87 estimated = 1,344 filled of 1,652, with 308 cells empty.

The 308 empty cells are the same 210 pairs plus 98 cells the nested gate demoted (75 `covalent_radius_pm`, 23 `electron_affinity_eV`); all 98 are `no_admitted_rule`. The live dispositions are 233 `no_admitted_rule`, 62 `inputs_absent` and 13 `not_derivable`. Every one of the 210 pairs is still empty in the element register and still unresolved in the live view: no estimate fills one of them, and no cell is filled silently. The old `ELEMENT_COMPLETION_STUDY` and the element register are left as they are; this study records the difference rather than rewriting the earlier face.

## 4. The split: deferred, low priority, non-blocking

P7 is recorded in the `GLM_IMPROVEMENT_ROADMAP` intake record as a closed part carrying the deferred, low-priority data task, with this study as its evidence. It waits on sources for the 210 cells, which is the owner's provenance decision, and it no longer blocks absorption of the roadmap document. The package must not fill these cells silently; the exact list is the task specification.

The 98 nested-gate demotions are also kept explicit in the report and tool output. They were not among the 210 of the first-gate study; they are shown so the live 308-cell empty layer has no hidden residue.

## 5. The marks, declared before the code

| mark | what must hold | how it is read |
|---|---|---|
| **P1** | the exact 210 (element, property) pairs are listed first, unique, and split 100 inputs absent, 97 no admitted rule and 13 not derivable | `p7_report()["unresolved_pairs"]` is the first key with `pairs_first_ok` true; `unresolved_counts` and the uniqueness check |
| **P2** | every one of the 210 pairs is empty in the element register and unresolved in the live completed view; none is filled silently | `all_empty_in_register`, `all_live_unresolved`, `no_silent_fill` |
| **P3** | the live view reconciles 1,257 measured + 87 estimated = 1,344 filled and 308 empty = the 210 + 98 nested-gate demotions (75 covalent radius, 23 electron affinity) | `recount`, `current_coverage_ok`, `nested_demoted_ok`, `union_matches_live` |
| **P4** | P7 is split off as a deferred, low-priority data task that waits on sources and does not block absorption of the roadmap document | `status`, `priority`, `waits_on`, `blocks_roadmap_absorption`, and the roadmap record's P7 part |
| **P5** | `tool chemistry p7` and its `pairs` argument answer with the exact 210 pairs first and its English routes reach it | `tool_wired` and `pairs_first_ok` from `p7_report()`; the default answer and `pairs` answer are checked line by line in `test_sparse_chemistry_p7.py` |
| **P6** | the path uses exact integers only, the supplied roadmap item is byte-identical, and no held check or Lean verification is claimed | `exact_path_ok` from `p7_report()`; `module_float_sites`, read-only bytes check, this study |

All six marks hold: P1-P6 met.

## 6. Files and checks

* The module: `src/glm_universal/reasoning/sparse_chemistry_p7.py`.
* The completion helper: `src/glm_universal/reasoning/element_completion.py` (`first_gate_estimate`).
* The tool: `src/glm_universal/runtime/toolbox.py` (`tool chemistry p7`, `tool chemistry p7 pairs` and English routes).
* The tests: `src/glm_universal/tests/test_sparse_chemistry_p7.py` (6 tests); `tests/test_connected_machine.py` names the tool module in its set.
* The study: `studies/SPARSE_CHEMISTRY_P7_STUDY.md` and `studies/SPARSE_CHEMISTRY_P7_STUDY.yaml`.
* The intake record: `source_material/INTAKE.yaml`, id `GLM_IMPROVEMENT_ROADMAP`.

`p7_report()` puts `unresolved_pairs` first, lists the 210 cells, checks that all are empty and unresolved, and reconciles the live 308-cell view. Focused checks: `test_sparse_chemistry_p7.py` 6/6, `test_element_completion.py`, `test_connected_machine.py` tool-set check; `tool chemistry p7` and `tool chemistry p7 pairs` at the GLM surface; `study_manifest --check`, `brief --check`, `intake check`, `tools dates` and `git diff --check`.

*Last altered 18 December 2026 (Phase 337 review).*
