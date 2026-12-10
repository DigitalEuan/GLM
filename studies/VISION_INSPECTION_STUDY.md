# The self-inspection — the GLM looking at its own substrate, promoted

## Tier 0 — the coarse read

**Question.** The supplied file `glm_vision_experiments_v14.py` says the GLM could use its method to look at its own substrate and consider things: "like visualizing a geometry but everything means something". What does that give the machine, and can it be made to do it?

**Verdict.** It gives one answer about one row of the GLM's own registers: what the carrier is (24 coordinates, a kind index, and whether it is a decodable meaning), its exact squared length, the three nearest rows, and the operations that reach it. That is now `tool inspect`, and it holds on all 149 lexicon rows. The item's other half — the filter, understand and cross-domain passes over ARC grid puzzles — is not promoted: the puzzles are not in this workspace, so it stays a library with its tests and no tool, and that is recorded as why it cannot be used here.

**Deciding figure.** 149 of 149 rows well formed, 149 of 149 with the geometry exact, 149 of 149 with the nearest three right, 2 refusals by name, and 4 of the 4 meaning kinds well formed.

**Recomputed by.** `glm_universal.reasoning.substrate_inspection.inspection_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`substrate_inspection.py`](../src/glm_universal/reasoning/substrate_inspection.py), reached as `tool inspect`; the grid half is [`vision_faculties.py`](../src/glm_universal/reasoning/vision_faculties.py)
**Supplied item:** `source_material/ToDo/glm_vision_experiments_v14.py` (969 lines, byte as supplied)
**Created 10 December 2026.**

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
* **Does not give:** the item's ARC half.  The inspection is promoted; the
  grid half stays a library with its tests and no tool, because the registers
  this machine answers about are not grids. The filter, understand and
  cross-domain passes over grid puzzles stay in `vision_faculties` with their
  tests and no tool, because the puzzles are not in this workspace and a grid
  answer is not a question this machine is asked. That is recorded in the
  intake record rather than counted as a gain.
* **Open:** Lean, as everywhere: no toolchain here.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import substrate_inspection as si; import json; print(json.dumps(si.inspection_report(), indent=2, default=str))"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool inspect energy'))"
PYTHONPATH=src python3 src/GLM.py -q "inspect the row energy"
```
