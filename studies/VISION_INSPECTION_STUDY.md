# The self-inspection — the GLM looking at its own substrate, promoted

## Tier 0 — the coarse read

**Question.** The supplied file `glm_vision_experiments_v14.py` says the GLM could use its method to look at its own substrate and consider things: "like visualizing a geometry but everything means something". What does that give the machine, and can it be made to do it?

**Verdict.** It gives two gains. The self-inspection half gives one answer about one row of the GLM's own registers: what the carrier is (24 coordinates, a kind index, and whether it is a decodable meaning), its exact squared length, the three nearest rows, and the operations that reach it. That is `tool inspect`, and it holds on all 149 lexicon rows. The grid half is now measured at scale on the 50 supplied `ARC_AGI/ARC_50` tasks through `reasoning/vision_grid.py` and `tool vision grid`: 600 candidates are proposed, the eight-dimension filter keeps 52 and cuts 548 (exact share 137/150) with 0 false cuts, one rule verifies on training and its test is solved (`1e0a9b12`), 0 are wrong, and 49 tasks are refused.

**Deciding figure.** 149 of 149 rows well formed, 149 of 149 with the geometry exact, 149 of 149 with the nearest three right, 2 refusals by name, 4 of the 4 meaning kinds well formed, 50 of 50 ARC_50 tasks read (167 training pairs, 53 test pairs), 600 proposals with 548 cut (137/150), 1 verified task solved 1 of 1 test, 0 wrong, 49 refused, 0 false cuts, and 5 of 5 P marks and 6 of 6 V marks met.

**Recomputed by.** `glm_universal.reasoning.substrate_inspection.inspection_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`substrate_inspection.py`](../src/glm_universal/reasoning/substrate_inspection.py), reached as `tool inspect`; the grid half is [`vision_faculties.py`](../src/glm_universal/reasoning/vision_faculties.py) and [`vision_grid.py`](../src/glm_universal/reasoning/vision_grid.py), reached as `tool vision grid`
**Supplied item:** `source_material/done/glm_vision_experiments_v14.py` (969 lines, byte as supplied)
**Created 10 December 2026.**
**Last altered 17 December 2026** (Phase 314 closed the intake: §9 records that no Lean file is owed, and the item is absorbed into `reasoning/substrate_inspection`, `reasoning/vision_faculties`, `reasoning/vision_grid` and `runtime/toolbox`; the §8 grid marks and P1–P5 stay met).
**Last altered 25 December 2026** (repository check: the tier-0 verdict and figure match the body, and the recomputed name is one resolvable function).

---

## 1. What the item offers, and what was already here

The file is the consolidated agent of fourteen experiments. Its own account of
itself gives three faculties: **filter** (visual feedback, to cut implausible
candidates), **understand** (build a picture and test it), and **cross-domain**
(check across modalities). v14 adds the pass this study works with:
**self-inspection** — the agent applies the same three faculties to the GLM's
own substrate.

Two ports were already in the package before this round:
`reasoning/vision_faculties.py` (the grid half: the candidate filter, the
picture building, the words round trip, its own 14 tests) and
`reasoning/substrate_inspection.py` (the self-inspection of four meaning kinds,
its own 7 tests). Neither was on the answering path. Nothing in the package
imports the sandbox or the item file.

## 2. The bar, declared before any measurement

Five marks. The study fails as a whole if any line fails.

| mark | what it claims |
|---|---|
| **P1** | **Every row is inspects and is well formed.** All 149 rows of the lexicon register are looked at, and each reports 24 coordinates and a kind index. |
| **P2** | **The geometry is exact by a second path.** Each row's `norm^2` equals the substrate's own `<v, v>` times the declared scale, computed by a different function than the report's. |
| **P3** | **The nearest three are right.** For each row, the three reported neighbours and their distances are exactly the shipped metric's first three, excluding the row itself. |
| **P4** | **A missing thing is refused by name.** An unknown row and an unknown register each raise a refusal that names what was asked for; nothing is returned empty. |
| **P5** | **The answer is computed.** A one-coordinate perturbation of `energy` moves its squared length, so the inspection reads the carrier and does not quote a table. |

Declared before the run: the four meaning kinds are checked too (each carrier
must report 24 coordinates, and the mask's delta-sigma reachability check must
run or say why it did not), and the **ARC half is not measured here** — the
item's data path `/home/z/my-project/GLM/arc_agi_15/data/training` is not in
this workspace. That is a limit of this round, not a result.

## 3. What the inspection says, in full

One row, `energy`, as the tool answers it:

```
carrier well-formed: 24 coords (yes), kind index 0 = none of the meaning kinds;
not a decodable meaning (DecodeError: meaning: checksum mismatch);
support 23 of 24 coordinates, peak coordinate 23 at 45;
norm^2 = 37317/16 exactly; the substrate's own <v, v> = 37317/128, which is norm^2 / 8;
nearest force at 8625/64, work at 125729/512, mass at 99291/128;
it can take address, nearest, mix.
```

The verdict that matters is the second line. **No row of the lexicon register is
a decodable meaning.** 135 of the 149 carry kind index 0 and 14 carry kind
index 1, but the codec's checksum refuses all 149 carriers, and the inspection
says so with the codec's own reason instead of pretending the row is a word the
machine can define. (The chemistry register reads the same way: `Hf` carries
kind index 72, which is no meaning kind at all.) That is the difference between
"looking at the geometry" and "looking up a table": the row is a vector the
solver built, and the machine can now see that and say it.

The four kinds the item carries are inspected the same way, and their carriers
are decodable: `number 42` (kind index 1), `day 20701` (carried as a number on
the calendar axis, the substitution stated), `mask 0x5A5A5A` (24-bit, Hamming
weight 12, with the Golay delta-sigma reachability check), and
`compound 6:6,1:12,8:6` (24 atoms, 3 elements).

## 4. The measurement

`inspection_report()` over the lexicon register takes 4 seconds:

| mark | declared | measured |
|---|---|---|
| **P1** | 149 of 149 well formed | 149 of 149 (135 at kind index 0, 14 at index 1), 0 of 149 decodable |
| **P2** | geometry exact by a second path | 149 of 149 (sum of squares = `<v, v>` × 8) |
| **P3** | nearest three right | 149 of 149 against `metric.rank_by_distance` |
| **P4** | two refusals by name | 2 of 2 (`no row named`, `no register named`) |
| **P5** | a perturbation moves the answer | 1 of 1 (`energy`'s norm² moves by 91) |

All five hold; `holds` is true.

## 5. Against the GLM

* `tool inspect energy` answers through `runtime.toolbox`, and `GLM.py -q
  "inspect the row energy"` reaches it through the sentence router.
* `tool inspect number 42`, `mask 0x5A5A5A` and `compound 6:6,1:12,8:6` answer
  the constructed forms; `tool inspect Hf in chemistry` answers a chemistry
  row; `hafnium` and `nope` are refused with the register's size in the
  refusal.
* `tool inspect` with no argument prints the census of §4.
* The gain is reached from the same surface the registers are asked about
  everywhere else: `tool inspect` is a `derive` tool, and the census reports
  its own marks, so the document stays true when the code moves.
* 10 tests in `tests/test_vision_inspection.py` pass, beside the 7 the port
  already had.

## 6. What it gives the machine

* **Gives:** an answer about one row of the substrate — its carrier's shape and
  kind index, whether the codec can decode it and why not if it cannot, its
  exact squared length in both the plain and the Griess form, its three nearest
  rows with exact distances, and the operations that reach it. Also the four
  meaning kinds looked at the item's three ways.
* **Reaches:** `tool inspect <row> [in <register>]`, `tool inspect number|
  day|mask|compound ...`, the sentence router, and `GLM.py -q`.
* **Shows:** the five marks of §4 and the 149-row census.
* **Does not give:** the item's ARC half at the full vision-agent level.
  The inspection is promoted. The grid half is measured at scale on the
  supplied ARC_50 tasks and reached as `tool vision grid` (§8), while the
  conditional recolour the item carries stays out of `vision_faculties` as §2
  records. That is recorded in the intake record.
* **Does not give:** Lean verification. No Lean file is owed for this item
  (§9).

## 7. Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import substrate_inspection as si; import json; print(json.dumps(si.inspection_report(), indent=2, default=str))"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool inspect energy'))"
PYTHONPATH=src python3 src/GLM.py -q "inspect the row energy"
```

## 8. The grid half at scale on the supplied ARC_50 tasks

Declared 17 December 2026 (Phase 313), before `reasoning/vision_grid.py`,
`reasoning/vision_grid_tasks.py` or the tool route was written. Section 2
recorded the earlier limit: the ARC half was not measured because the puzzles
were not in this workspace. The supplied `ARC_AGI/ARC_50` item now carries
the 50 ARC training tasks byte-identical to `arc_agi_17`; this section takes
the grid half at scale on those 50 tasks. It uses the ported
`reasoning/vision_faculties.py` (`understand`, `filter_candidates`, `verify`)
unchanged; no candidate vocabulary or filter dimension is added. The
measurement reads the supplied files and stores no rule.

| mark | what it claims |
|---|---|
| **V1** | All 50 supplied `ARC_AGI/ARC_50/data/training` task files are read; each has at least one training pair and at least one test entry with input and output; all grids are rectangular with colours in 0..9; the 50 tasks carry 53 test pairs. |
| **V2** | On every task `understand` proposes at least one candidate, every candidate is looked at with all eight dimensions, and `kept + cut = proposed`; the per-task and total proposed, kept and cut counts are reported exactly. |
| **V3** | Every candidate the filter cuts carries at least one named look reason; the report counts and names every verified candidate the filter cuts (the false cuts) per task and in total, so the filter's soundness is a measured number and not an assumption. |
| **V4** | Every candidate `verify` accepts reproduces every training pair on independent replay, with 0 replay mismatches; the kept verified candidates' predictions are compared with all 53 supplied test outputs, and a task counts solved only when all kept verified candidates predict the same grid and it equals the stored output; disagreement is counted ambiguous, and no candidate verification is false. |
| **V5** | The visual filter removes more than half of all proposals before verification on these 50 tasks (`cut / proposed > 1/2`); the exact proposed, kept and cut counts and the exact rational share are reported. |
| **V6** | The report is live and exact: `tool vision grid` and the English route `read the vision grid report` answer with the same census, the stored measurement `reasoning/_data/vision_grid_study.json` matches a fresh report, no float literal, `float()` call or certain float division sits in `vision_faculties.py`, `vision_grid.py` or `vision_grid_tasks.py`, and the earlier 14 vision-faculty tests still pass. |

The study fails as a whole if any V mark fails. Declared before the first
run: the cut bar is `1/2`; the filter is not changed to improve its cut; the
old quarter-turn report of §4 and its tests stay as they are.

### What came out

**6 of 6 V marks met.** `vision_grid_report()` (stored in
`reasoning/_data/vision_grid_study.json`) reads the supplied
`ARC_AGI/ARC_50/data/training` directory: 50 task files, 167 training pairs
and 53 test pairs. Across the 50 tasks `understand` proposes 600 candidates
(12 or 13 per task; the tasks whose pairs are unchanged also get `identity`),
the eight-dimension filter keeps 52 and cuts 548 — the exact share
`137/150`, about 91.3 % — and no cut candidate lacks a named reason. No
candidate that verifies on the training pairs is cut (0 false cuts). One
rule verifies on the training pairs: `rotate_90` on `1e0a9b12`; it predicts
the stored test output exactly, so 1 test pair is solved, 0 wrong, 0
ambiguous and 52 test pairs (49 tasks) are refused. `ae58858e` is not solved
by this port because `vision_faculties.py` leaves out the conditional
recolour that `vision_stack.py` carries; that limit is the module's own,
recorded in its docstring, and is not changed here.

| mark | result |
|---|---|
| **V1** | met: 50 of 50 supplied task files read, 0 errors, 167 training pairs, 53 test pairs, all grids rectangular with colours 0..9 |
| **V2** | met: every task proposes at least one candidate, all eight look dimensions are recorded, 600 proposed, 52 kept, 548 cut, kept + cut = proposed on all 50 tasks |
| **V3** | met: 0 cut candidates without a reason; 0 verified candidates cut (0 false cuts, no false-cut task) |
| **V4** | met: 0 replay mismatches over accepted candidates; 1 verified task (`1e0a9b12`), 1 kept verified candidate, 1 test pair correct, 0 wrong, 0 ambiguous, 52 refused, all 53 test pairs compared |
| **V5** | met: cut/proposed = 137/150, greater than the declared bar 1/2; counts 600/52/548 exact |
| **V6** | met: `tool vision grid` and `read the vision grid report` answer, the stored report is current, no float site or certain float division sits in `vision_faculties.py`, `vision_grid.py` or `vision_grid_tasks.py`, and the earlier 14 tests pass beside the 7 new tests |

No rule is stored and no candidate vocabulary or filter dimension is added;
the ported `vision_faculties.py` is used unchanged. The `tool vision grid`
answer states the census and the marks, and the English route reaches it.
The study's old quarter-turn report still builds 13 candidates, keeps 12,
cuts 1 and verifies 2.

*Re-running §8:* `PYTHONPATH=src .venv/bin/python -c "from glm_universal.reasoning import vision_grid as vg; import json; print(json.dumps(vg.vision_grid_report(), indent=2, sort_keys=True))"`

## 9. Lean obligations

No Lean file is owed. The marks are exact counts and checks over supplied
data; the study states no finite theorem to prove, and no Lean file is claimed
or checked. The intake ledger records `lean_not_owed` with this study and the
same date, 17 December 2026.
