# Does Reversibility Cool a Computer? — reproducible package

A measured study of Landauer's principle on the substrate of the **Geometric
Language Machine (GLM)**, with the optimal read/write/delete procedure that
follows from it.

**Study date.** 29 December 2026.
**GLM commit.** `61929ef4b70e66a402c8b169bd921258b1dba304` (also in `GLM_COMMIT.txt`).
**Everything here is exact arithmetic** — `int` and `Fraction` only, no float on
any path that feeds a result, nothing sampled, no seed used.

---

## The result in one paragraph

Reversible bit operations reduce the **Landauer** component of computational
heat to *exactly zero* — measured by enumerating the whole domain of every
operation tested. They do **not** reduce the **total**: at the CMOS constants the
GLM's own package already states, one switching event costs **85,336.75 times**
the Landauer price of erasing a bit, so a reversible route that needs twice the
operations runs **twice as hot**. From the measured exchange rate
`R = E_switch / (k_B T ln 2) = 85,336.75` the optimal operational procedure
follows exactly, and it is nearly the reverse of the slogan's: **minimise
operations, not erasure.** Twelve procedures are derived, each licensed by a
measurement, and all twelve hold. Extending the model to reads, writes and
deletes sharpens this: the delete that Landauer's principle is stated for is the
*cheapest* of the three accesses, an overwrite is an unbudgeted delete that an
XOR write avoids at the same operation count, and in a mixed workload erasure
accounts for **1.1718 × 10⁻⁵** of the total heat.

---

## What is in this package

```
README.md                     this file
GLM_COMMIT.txt                the GLM commit the study was taken against
reproduce.sh                  reproduces everything from a clean clone

paper/PAPER.md                the paper, in Markdown (14 sections, 3 appendices)
paper/PAPER.pdf               the same paper, 13 pages, six figures embedded,
                              including Appendix D on computing from noise

figures/fig1_erasure_ledger.png    bits erased by each operation, measured
figures/fig2_the_gap.png           the two terms of the heat, on a log scale
figures/fig3_same_work.png         the same work, two routes
figures/fig4_break_even.png        where reversibility starts paying
figures/fig5_access_model.png      read, write and delete on both axes
figures/fig6_optimality_map.png    why erasure barely moves the bill

data/*.json                   23 files: every report the instrument produces,
                              as exact rationals with decimal mirrors

code/landauer_thermal.py     the instrument (installed into the GLM tree)
code/test_landauer_thermal.py 85 tests over the marks, physics, access model,
                              rendering, noise-native appendix and tool surface
code/LANDAUER_THERMAL_STUDY.md  the study document, in the GLM's own format
code/LANDAUER_THERMAL_STUDY.yaml its manifest
code/make_figures.py         draws all six figures from the instrument
code/make_pdf.py             renders the paper to PDF

patch/toolbox_and_figures.patch  the changes to existing GLM files
patch/CHANGED_FILES.txt          the full list of files this study touched
MANIFEST.sha256              checksums of every file in this package
```

---

## Reproduce it

```bash
./reproduce.sh
```

That clones the GLM at the pinned commit into `./work/GLM`, installs the study
into it, re-runs every report, re-generates every figure, re-renders the paper,
runs the 85 tests, and **diffs the fresh data against `data/` in this package**.
It finishes by telling you whether every recomputed figure matched byte for byte.

Against a clone you already have:

```bash
./reproduce.sh --glm /path/to/GLM --out ./reproduced
```

By hand, from the GLM repository root:

```bash
cp code/landauer_thermal.py        <GLM>/src/glm_universal/reasoning/
cp code/test_landauer_thermal.py   <GLM>/src/glm_universal/tests/
cp code/LANDAUER_THERMAL_STUDY.md  <GLM>/studies/
cd <GLM>
git apply patch/toolbox_and_figures.patch     # adds `tool landauer`

PYTHONPATH=src python3 src/GLM.py -a "tool landauer"
PYTHONPATH=src python3 src/GLM.py -a "tool landauer optimal"
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_landauer_thermal.py -q
PYTHONPATH=src python3 code/make_figures.py --out figures
```

**Dependencies.** `pyyaml` (the GLM requires it), `pytest`, `matplotlib`,
`reportlab`, `pypdf`. `reproduce.sh` installs them into `./work/pylibs` if they
are missing.

---

## Transparency: what was predicted, what was measured

Ten marks were **declared before the instrument was run**, and all ten are
reported in the paper whatever they turned out to be (paper §11).

- **L1–L3 confirmed the received expectation.** Reversible operations erase
  exactly nothing; irreversible ones erase a positive number of bits; the
  reversible route's Landauer-bounded temperature rise is strictly lower — in
  fact exactly zero.
- **L4–L6 were declared in advance as qualifications or refutations** of that
  expectation, and they are the ones that carry the result: the reversible route
  does *not* lower total heat; a bit flip is not an erasure; a carrier in the
  Golay code pays an unavoidable 12-bit normalisation tax.
- **A1–A4** were declared for the read/write/delete extension, at the owner's
  prompting, and all four hold.

**An error in our own work is disclosed in the paper (§11).** The first draft
built the Gray successor map as the binary successor written twice; the erasure
conclusion was right for the wrong reason. It was caught by a control that is
now part of the test suite, and the control exists because the error occurred.

**Constants are separated into declared and derived (paper §4).** *k*<sub>B</sub>,
*T*, the CMOS voltage and capacitance and the ln 2 bounds are the GLM's own, read
from `PhysicalCostLayer`. The thermal mass — the study's only free parameter,
needed to turn heat into kelvin — is declared explicitly and quarantined: every
comparison between routes is a **ratio**, and no ratio depends on it.

**No held command of the GLM repository was run.** `AGENTS.md` §0 holds
`corpus --check/--refresh/--write/--remeasure`, the cache census, the pinned
takes and the sign-off gates by the owner's standing decision of 12 December
2026. None was needed and none was run. `figures --write` and
`study_manifest --sync` were used; neither is held.

**One pre-existing failure is reported and was not touched.**
`test_repository_hygiene.py::test_no_tracked_file_exceeds_the_bound` fails on a
clean checkout of the pinned commit too, on 29 supplied files under
`source_material/` exceeding 10 MB. Verified by stashing this study's changes.

---

## What this package does not claim

No claim about any real device; the CMOS constants are the package's stated
choices and the thermal model is a single lumped capacity, so absolute kelvin
figures are order-of-magnitude while ratios are exact. No new Lean proof: the
physical layer's claims were already proved in `GLM.PCGS`, and what this study
adds is measurement by exhaustive enumeration, not theorem. Gate operation
counts are for this substrate's own 3-bit blocks. Procedure P7 assumes an
overwrite is admissible. Full limits are stated in the paper, §13.

---

## Provenance

The substrate is the Geometric Language Machine, by **E R A Craig
(DigitalEuan), New Zealand** — <https://github.com/DigitalEuan/GLM>.

This study added one instrument, one test file, one study document and one tool
entry to that repository, and altered no supplied material. The instrument is
built on `reasoning/reversible.py`, `reasoning/substrate_cognition.py`,
`reasoning/pcgs.py::PhysicalCostLayer`, `substrate/mog.py` and
`substrate/golay_decode.py`; it substitutes for none of them.

---

## Verified reproduction

`./reproduce.sh --glm <clone>` was run against the study's own clone on
29 December 2026 and reported:

```
85 passed
wrote 16 data files
wrote fig1..fig6
IDENTICAL: every recomputed figure matches data/ byte for byte.
```

Checked independently afterwards:

| artefact | reproduces byte-identically |
|---|---|
| all 16 `data/*.json` | **yes** |
| all 6 `figures/*.png` | **yes** |
| `paper/PAPER.pdf` | same 507,304 bytes; the **bytes differ only** because reportlab embeds a creation timestamp. The content is identical. |

So the numbers, the pictures and the typesetting are deterministic. Only the PDF's
embedded `CreationDate` moves.
