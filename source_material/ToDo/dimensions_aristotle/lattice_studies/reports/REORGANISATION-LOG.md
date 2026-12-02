# Repository reorganisation log (phase 2, 2026-10-12)

The upload had study reports, source material, duplicated snapshots and newly added files all
at the top level. Phase 2 reorganised it into four areas. Every move is recorded below.
Contents were not edited during the moves, except where §4 says so. Git history keeps
every file (`git log --follow <new path>` traces it back to its old name).

## 1. New layout

```
README.md                    entry point (what is where, how to build)
ARISTOTLE_SUMMARY.md         phase-1 summary (unchanged)
RequestProject/GLM/*.lean    machine-checked proofs (Lean 4 / Mathlib)
reports/                     study reports written in this project
experiments/                 exploratory computations (not formally verified)
source_material/             the user's Designed-Dimensions material, organised
```

## 2. Moves

### 2.1 Reports and experiments (written by Aristotle in phase 1)

| Old path | New path |
|---|---|
| `STUDY-REPORT.md` | `reports/01-golay-optimality-report.md` |
| `SOURCE-MATERIAL-AUDIT.md` | `reports/SOURCE-MATERIAL-AUDIT.md` |
| `explorations/` (4 files) | `experiments/phase1-explorations/` |

### 2.2 Source material (the user's upload)

| Old path | New path | Note |
|---|---|---|
| `STUDY-OVERVIEW.md` | `source_material/STUDY-OVERVIEW.md` | master record |
| `design-track/` (23 files) | `source_material/design-track/` | primary source for the GLM question |
| `design-track/Void-Complex_Protocol_v1.md` | `source_material/design-track/Void-Complex_Protocol_v1.1.md` | renamed to the version its contents carry (audit §2.2) |
| `design-track/census23/Void-Complex_Protocol_v1.md` | `source_material/design-track/census23/Void-Complex_Protocol_v1.2.md` | as above |
| `Designed-Dimensions_consolidated/` (199 files) | `source_material/paper/consolidated/` | canonical paper edition (55 pp, complete checksum manifest) |
| `sortie3-package/` | `source_material/packing-track-archive/sortie3-package/` | packing-track snapshot |
| `Designed-Dimensions_fourth-sortie/` | `source_material/packing-track-archive/sortie4-package/` | renamed for uniform ordering |
| `Designed-Dimensions_fifth-sortie/` | `source_material/packing-track-archive/sortie5-package/` | renamed for uniform ordering |
| `sortie6-package/` | `source_material/packing-track-archive/sortie6-package/` | |
| `phantom-hunt-certrep/` | `source_material/packing-track-archive/phantom-hunt-certrep/` | |
| `golay_benchmark.cpython-312.pyc`, `mirror_benchmark.cpython-312.pyc` | `source_material/archive/bytecode/` | compiled bytecode; sources are in `design-track/` |

### 2.3 Files newly added by the user for phase 2

| Old path (top level) | New path | Why there |
|---|---|---|
| `DesignSpec_v1.pdf` | `source_material/design-track/DesignSpec_v1.pdf` | design-track deliverable D1 |
| `census_base.py`, `census_frames.py`, `void_load.py` | `source_material/design-track/census/` | void-complex census (CP-RE16) scripts |
| `census23_frames_log.txt` | `source_material/design-track/census/` | status record for `census_frames.py` |
| `Designed-Dimensions_cover.html` | `source_material/paper/supplementary/` | paper cover page |
| `fig5_attacks.py`, `fig6_constants.py` | `source_material/paper/supplementary/` | figure scripts for the paper |
| `attack_e_report.txt`, `attacks_report.txt`, `phantom_hunt_report.txt`, `certification_report.txt` | `source_material/paper/supplementary/` | output reports of the paper's scripts |

### 2.4 Removed (byte-identical duplicates)

| Removed | Identical copy kept at |
|---|---|
| `attack_e_certify.py` | `source_material/paper/consolidated/attack_e_certify.py` |
| `conjecture_attacks.py` | `source_material/paper/consolidated/conjecture_attacks.py` |
| `phantom_sdp.py` | `source_material/paper/consolidated/phantom_sdp.py` |
| `Designed-Dimensions_Study.pdf` (49 pp) | `source_material/packing-track-archive/sortie3-package/Designed-Dimensions_Study.pdf` |
| `Phantom-Hunt` report PDF | `source_material/packing-track-archive/phantom-hunt-certrep/report/` |

Identity was checked with SHA-256 before deletion. (PDF files are excluded from git by the
project's `.gitignore`, so they live only in the working tree.)

## 3. Added in phase 2

| Path | What |
|---|---|
| `reports/02-designed-substrate-study.md` | the phase-2 report (designing the substrate) |
| `reports/REORGANISATION-LOG.md` | this file |
| `experiments/README.md` | index of all experiments |
| `experiments/design/` | phase-2 experiments, with `logs/` |
| `source_material/design-track/census/reproduction/` | outputs of re-running the census scripts here |
| `RequestProject/GLM/Tag.lean`, `Steiner.lean`, `Leech.lean`, `LeechKissing.lean` | new Lean developments |

## 4. Edits to source files

* `source_material/design-track/census/census_base.py` and `void_load.py`: the hard-coded
  absolute paths (`/home/z/my-project/...`) were replaced by
  environment variables with relative defaults (`DT_BASE_DIR`, `DT_OUT_DIR`, `DT_SCRATCH`).
  The original paths are kept in comments. No logic was changed.
* `reports/01-golay-optimality-report.md`: paths to `explorations/` updated to
  `experiments/phase1-explorations/`. Content unchanged otherwise.
* `reports/SOURCE-MATERIAL-AUDIT.md`: addendum §7 added for the new files; path names in the
  older sections still refer to the original upload layout (see the table in §2 above).
* `source_material/design-track/Void-Complex_Protocol_v1.1.md` (line 91) and
  `source_material/design-track/census23/Void-Complex_Protocol_v1.2.md` (line 95), phase 4:
  the body text of map test M2 still gave |M₂₄| = 311,351,040 although both files carry the
  erratum header. Changed to "|M₂₄| = 244,823,040 as a literature anchor; corrected from v1's
  311,351,040 per the erratum above". No other line of either file was touched.

## 5. Phase 5

* `HPSKL.txt` (uploaded at the top level) moved to `source_material/HPSKL.txt` with `git mv`;
  content unchanged.
* Added: `reports/05-hpskl-free-space-and-open-items.md`, `experiments/hpskl/`,
  `experiments/soft-free/`, `experiments/open-items/`, and the Lean files `HPSKLLeech.lean`,
  `QuantumDiscrimination.lean`, `HPSKLVerdict.lean`, `SoftResolve.lean`,
  `GolayExtWitness.lean`, `GolayExtMirror.lean`.
