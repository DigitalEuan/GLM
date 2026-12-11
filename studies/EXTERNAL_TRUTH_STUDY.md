# External ground truth — what the world says, beside what the machine holds

## Tier 0 — the coarse read

**Question.** The roadmap's P5 asks for validation against facts outside the package: authoritative definitions and stable reference values, each record carrying a source, a retrieval date, a unit and its exactness status. Does a declared ledger of 41 records compare the machine's own values against the SI's defining constants, the standard atomic weights and four physics identities, without writing to any register?

**Verdict.** The machine's values agree with the external table where it gives a single value: all seven defining constants of the SI are the brochure's exact values, in the dimension of their units; all 30 standard atomic weights are classified; and the four physics identities give the SI derived unit each one names. The report separates the four classes — 31 records externally supported and internally consistent, 10 externally disputed or source-dependent, 0 internally inconsistent — and names 88 register values with no record at all. It writes nothing: the four files it reads are byte-identical across a run.

**Deciding figure.** 41 records in 3 domains, 5 of 5 marks, 31 supported, 10 source-dependent, 0 inconsistent, 88 register values with no record.

**Recomputed by.** `glm_universal.reasoning.external_truth.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`external_truth.py`](../src/glm_universal/reasoning/external_truth.py)
**Supplied item:** `source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md`, P5, byte as supplied
**Created 11 December 2026** (the marks of §2 were written before the module named above existed).
**Last altered 11 December 2026** (the census line names how many supported weights rest on the register's precision; the bromine row is now CIAAW's point `79.904(3)`, §6).

---

## 1. What the item offers, and what is taken from it

The roadmap asks for "a small external-ground-truth validation layer for facts that have authoritative definitions or stable reference values", with three rules: each record carries a source, a retrieval date, a unit, and whether it is a definition, a measurement or a derived value; the layer "never overwrite[s] the project's exact register automatically"; and it produces a discrepancy report that separates four classes:

* internally consistent but externally unvalidated;
* externally supported and internally consistent;
* internally inconsistent;
* externally disputed or source-dependent.

Its exit gate is one line: "Discrepancy report for SI, chemistry, and selected physics facts; no silent overwrites".

This round takes P5, and only P5. It is the next package the roadmap leaves open in its own order: P0, P1, P2, P3 and P4 are taken, and P6 and P7 come after P5.

## 2. The marks, declared before the module was written

Five marks. Each is a count over the declared ledger, so a miss is a number and not an opinion.

| mark | what it claims | met when |
|---|---|---|
| **E1** | every record is complete | all 41 records carry an id, a domain, a quantity, a unit, a status, a source and a read date; 0 missing |
| **E2** | the seven defining constants of the 2019 SI match the brochure | 7 of 7 agree on the exact value and on the dimension of the unit; 0 disagreements |
| **E3** | every standard atomic weight record is judged, and a disagreement is named | 30 of 30 are classified into one of the four classes, 0 unclassified; a register digit outside its standard interval is reported with both numbers |
| **E4** | every declared physics identity has the dimension of the SI derived unit it must produce | 4 of 4 agree; 0 wrong |
| **E5** | the report writes nothing | the SHA-256 of each of the four files the report reads is the same before and after one run; 4 of 4 match |

Declared with the marks, before the code:

* **The ledger is 41 records**: 7 SI defining constants, 30 standard atomic weights (the elements whose weights the tree already transcribes, in `reasoning/intervals.py`), and 4 physics identities. The chemistry leg is 30 and not a hand-picked dozen because the tree's own transcription is 30 rows and a partial check would hide a row.
* **What counts as agreement.** A defining constant agrees when its exact rational value equals the brochure's, and its dimension equals the vector the SI unit has over the ten axes `(L M T I H N J A S B)`. A standard atomic weight agrees when the register's digit lies inside the standard interval the table gives for the element, or inside the interval its stated precision allows; a value outside the interval is *internally inconsistent* and is named with both numbers.
* **A source-dependent standard is not a disagreement.** Ten of the 30 elements have a standard interval because natural materials differ in isotopic composition. A register digit inside that interval is consistent *and* source-dependent, which is the roadmap's fourth class; it is not called externally supported at a single value, because there is no single value.
* **No float is built anywhere** (D7). Every value is a `Fraction`; the interval is the package's own `reasoning.intervals.Interval`.
* **The register is read, never written** (the item's own rule). The module opens four files for reading and opens none for writing. E5 states that as a digest match, not as a promise.
* **The date of reading is 11 December 2026, for every record.** The SI values were read from the BIPM's published table that day; the standard atomic weights are the tree's own transcription of the 2021 table, and the round checks the transcription against the published table rather than fetching a second copy.

## 3. The records and their sources

The three domains, and where each side of the comparison comes from:

| domain | records | the external side | the machine's side |
|---|---|---|---|
| SI | 7 | BIPM, *The International System of Units (SI)*, 9th edition (2019), §2.2 and Table 1; CGPM Resolution 1 (2018) — exact values, no uncertainty | `semantics.reference.SI_DEFINING_CONSTANTS`, which holds each value as an exact `Fraction` and its ten-axis dimension |
| chemistry | 30 | CIAAW/IUPAC, *Standard Atomic Weights 2021* (IUPAC Technical Report, *Pure Appl. Chem.* 2022, doi:10.1515/pac-2019-0603); the digits are the tree's transcription in `reasoning.intervals.IUPAC_WEIGHTS` | the chemistry register, `data_objects/_data/elements_118.json`, field `atomic_weight_u`, an exact rational |
| physics | 4 | the SI derived units of the same brochure: N = kg m s⁻², J = kg m² s⁻², Pa = kg m⁻¹ s⁻², m/s | the physics register, `data_objects/_data/physics_660.json`, exact exponent vectors over the same ten axes |

The four identities, each read from the register's own vectors and combined by the law:

| identity | combination | must give |
|---|---|---|
| speed = distance / time | length − time | m/s |
| force = mass × acceleration | mass + acceleration | N |
| energy = power × time | power + time | J |
| pressure = force / area | force − area | Pa |

The combination is the addition of exponents. `semantics.reference` exports no product of two vectors, so the sum is done in this module over the vectors the register exports, and that is stated rather than hidden (D21: no second definition of a vector).

## 4. The measurement

`external_truth.summary()` runs the whole ledger in about 0.02 seconds. All five
marks held, and no mark was moved to make one hold:

| mark | outcome |
|---|---|
| **E1** | met — 41 of 41 records carry every field, 0 missing |
| **E2** | met — 7 of 7 defining constants agree on the exact value and on the dimension, 0 disagreements |
| **E3** | met — 30 of 30 standard atomic weights classified, 0 unclassified, 0 inconsistent |
| **E4** | met — 4 of 4 identities give the declared SI derived unit, 0 wrong |
| **E5** | met — 4 of 4 files byte-identical across the run |

The seven defining constants, each read from the BIPM's table and compared with
`semantics.reference.SI_DEFINING_CONSTANTS`:

| constant | the brochure's value | unit | dimension |
|---|---|---|---|
| Δν_Cs | 9 192 631 770 | Hz | T⁻¹ |
| c | 299 792 458 | m/s | L T⁻¹ |
| h | 6.626 070 15 × 10⁻³⁴ | J s | L² M T⁻¹ |
| e | 1.602 176 634 × 10⁻¹⁹ | C | T I |
| k | 1.380 649 × 10⁻²³ | J/K | L² M T⁻² Θ⁻¹ |
| N_A | 6.022 140 76 × 10²³ | mol⁻¹ | N⁻¹ |
| K_cd | 683 | lm/W | L⁻² M⁻¹ T³ J S |

All seven agree on both columns. `K_cd` is the one worth naming: lm/W is
cd sr kg⁻¹ m⁻² s³, and this package puts the steradian on its `S` axis, so the
vector is `(-2, -1, 3, 0, 0, 0, 1, 0, 1, 0)` and both sides read it the same way.

The chemistry register, symbol by symbol:

* **10 of the 12 interval rows** — H, B, C, N, Mg, Si, S, Cl, Ar, Tl — hold a
digit inside the standard interval. These are **externally disputed or
source-dependent**: the element's weight depends on the material, so there is
no single value for the register to be equal to.
* **2 interval rows** — Li (7 u against [6.938, 6.997]) and O (15.999 against
[15.99903, 15.99977]) — hold a digit just outside the interval that the
register's own stated precision still reaches. They are supported at that
precision and the note says so.
* **18 point rows** agree with the table: 3 equal its central value exactly
(K, Ti and V), ten lie inside the uncertainty it states without equalling the
central value (He, Be, F, Ne, Na, P, Ca, Cr, Ni, Zn), and 5 are equal only at
the register's stated precision (Al, Fe, Co, Cu and Br). Br is the row that
used to be typed as an interval; CIAAW gives the same digits as a point,
`79.904(3)`, and the class does not move (§6).
* **7 of the 20 supported weights rest on the register's own precision, not on the table's uncertainty.** The report names them (`report()["precision_only"]`: Li, O, Al, Fe, Co, Cu, Br) so the count of 20 cannot hide a shortfall: the register quotes fewer digits than the table does (Cu is held as 63.55 against 63.546(3)), and the two are equal only to the digit the register keeps.
* **0 rows** hold a digit outside the standard interval, so there is nothing
_internally inconsistent_ to report for the register.
* **88 of the 118 register values** have no record here at all: the tree
transcribes 30 standard atomic weights and the register holds 118 elements.
Those 88 are the fourth class, *internally consistent but externally
unvalidated*, and the module names every one.

The transcription was checked against the published table as well as used: all
30 rows of `reasoning.intervals.IUPAC_WEIGHTS` equal CIAAW's current table
(the 2024 table, which leaves these 30 rows as the 2021 report gave them). A
reader who doubts a digit can compare the two tables directly.

The four physics identities, each combined from the register's own vectors:

| identity | combination | result | the unit it must give |
|---|---|---|---|
| speed = distance / time | L − T | L T⁻¹ | m/s, L T⁻¹ |
| force = mass × acceleration | M + (L T⁻²) | L M T⁻² | N, L M T⁻² |
| energy = power × time | (L² M T⁻³) + T | L² M T⁻² | J, L² M T⁻² |
| pressure = force / area | (L M T⁻²) − L² | L⁻¹ M T⁻² | Pa, L⁻¹ M T⁻² |

All four agree, and the first also equals the register's own `speed` vector,
which is what makes the check a check of the register and not a copy of it.

## 5. The four-class discrepancy report

The report separates the four classes like this, and reads the four files
without writing them.

| class | records | which |
|---|---|---|
| externally supported and internally consistent | 31 | 7 SI constants, 20 standard atomic weights, 4 physics identities |
| internally consistent but externally unvalidated | 88 | the register's element weights that no record covers |
| internally inconsistent | 0 | none: no register digit is outside its standard interval |
| externally disputed or source-dependent | 10 | the interval weights H, B, C, N, Mg, Si, S, Cl, Ar, Tl |

The classes count records: no record is in the fourth class, because a register
value with no external record was never compared. That class is counted apart
(`unvalidated`) and every one of its symbols is named. Of the 20 supported
weights, 7 rest on the register's stated precision and are named
(`precision_only`), so the count cannot hide a shortfall. The census line of
`tool world` states the same figure: 7 of the 20, with the seven named.

The classes add up: 31 + 10 records, and 88 register values that are not
records. Nothing was overwritten to make a class empty: the module opens the
four files for reading, and E5 hashes them before and after the run.

## 6. What the review found, and what it changed

The module was read again after it was written, and three changes came out of
that read:

* **The class counts were mixing records with non-records.** `report()` added
the 88 unvisited register weights into the fourth class, so one count held 41
records and 88 values that were never compared. The classes now count records
only, the 88 are counted apart (`unvalidated`) and named, and
`records_by_class` and a constant `written: False` field — a claim the report
never measured — were cut.
* **A digit equal only at the register's precision was inside the supported
count with no line of its own.** Seven of the 20 supported weights (Li, O, Al,
Fe, Co, Cu, Br) are equal only to the last digit the register keeps — Cu is
held as 63.55 against 63.546(3). The report now names them in
`precision_only`, and §4 says so.
* **One row of the tree's transcription did not match the published table in
kind.** `reasoning.intervals.IUPAC_WEIGHTS` typed bromine as an interval
[79.901, 79.907]; the full CIAAW table gives `79.904(3)` — the same digits,
read as a point with an uncertainty. So Br's class was a property of the
transcription and not of the world. The row has since been corrected; the
paragraph below records the change and both readings.

The row now reads `("Br", "pm", "79.904", "0.003")` in place of
`("Br", "interval", "79.901", "79.907")`. The interval is the same either
way, [79.901, 79.907], so Br's class does not move: it was supported at the
register's stated precision, and it still is. The one study that measured the
row was re-taken: `SUBSTRATE_NATIVE_COGNITION_STUDY` §3.6 now reads 15 point
differences rather than 14, because a point row has a central value to differ
from; its 23 inside the standard, 7 at the register's precision and 0
inconsistent do not move, and neither does this report's 31 supported and 10
disputed.

The values themselves were checked against the publishers: every SI constant
is the BIPM's exact value, and all 30 chemistry rows are CIAAW's 2021 digits
(the 2024 table leaves these rows as they were).

## 7. What this round does not do

* It does not fetch a second copy of the chemistry table into the tree. The digits stay the tree's transcription; the round compares them with the published table by eye and names the limit: the two sides were written by the same hand, so a slip would have to be seen by a reader, and the module cannot catch it.
* It does not validate a fact the tree does not hold. A record is only made where the machine already has a value; a source value the machine does not hold would be a supply, which is a different job (D22).
* It does not check the units of the register's other 722 quantities, nor the chemistry register's ten other columns.
* It does not settle an externally disputed value; it names the class and stops.

## 8. Asking for it

The report used to be reached only by running the study's command. It is now on
the answering path: a user asks, and `runtime.router.ask_routed` gives the
question to `tool world` after the planner refuses it, under the rule every
phrased tool keeps — the phrase is used only when the tool answers, so no
answer is replaced and no refusal is replaced by another refusal.

The shapes it reads, all anchored to the whole question:

| a user asks | what the tool runs | what comes back |
|---|---|---|
| `the discrepancy report` | `tool world` | the four classes over 41 records, and the 88 unvisited weights |
| `is iron externally supported` | `tool world iron` | the register's 55.84 u, the table's [55.843, 55.847] u, the class and the source |
| `what does the world say about the speed of light` | `tool world the speed of light` | both 299792458 m/s, the class, BIPM's source and the read date |
| `which register values are externally unvalidated` | `tool world unvalidated` | the 88 symbols, named |

A record is found by its id, by an element's symbol or name, or by the
quantity it names; the longest quantity that matches wins, so `speed of light`
is the constant and not the speed identity. A question naming something the
ledger does not hold is refused, and the tool's refusal names the thing:

```
$ PYTHONPATH=src python3 src/GLM.py -q "is iron externally supported"
SURFACE toolbox (phrased, after the planner refused)
ANSWER  world: standard atomic weight of Fe (chemistry, measurement, unit u) --
        the machine holds 55.84 u; the world says [55.843, 55.847] u;
        externally supported and internally consistent, equal at the register's
        stated precision, not inside the table's own uncertainty. Source: CIAAW/
        IUPAC, Standard Atomic Weights 2021 ...
```

The tool is `tool world`, declared in `runtime/toolbox.py` beside the others,
and every figure it prints is recomputed by this module.

## 9. Files

* `src/glm_universal/reasoning/external_truth.py` — the ledger, the comparison, the report.
* `src/glm_universal/tests/test_external_truth.py` — the tests of the marks, and of the answering path.
* `src/glm_universal/runtime/toolbox.py` — `tool world`, and the six English shapes that reach it.
* `studies/EXTERNAL_TRUTH_STUDY.md`, `studies/EXTERNAL_TRUTH_STUDY.yaml` — this study and its manifest.

## 10. Re-running it

```bash
PYTHONPATH=src python3 src/GLM.py -q "the discrepancy report"
PYTHONPATH=src python3 src/GLM.py -q "which register values are externally unvalidated"
PYTHONPATH=src python3 -c "from glm_universal.reasoning import external_truth as e; print(e.summary())"
PYTHONPATH=src python3 -m glm_universal.reasoning.external_truth
PYTHONPATH=src .venv/bin/python -m pytest src/glm_universal/tests/test_external_truth.py -q
```
