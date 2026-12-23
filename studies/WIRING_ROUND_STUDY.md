# Wiring round: VNA traces, audio and puzzle inputs, and what the GLM can reach

## Tier 0 — the coarse read

**Question.** Can one wiring round read the owner's supplied calibrated VNA S11(f) traces and the supplied audio and puzzle inputs into the GLM as exact answer surfaces, repair the reasoning wiring census, and measure exactly how the rest of the machine is plugged in and available to the GLM — with supplied bytes unchanged, the holds kept, the iron catch test unchanged and no Lean or measured-RF claim?

**Verdict.** To be measured.

**Deciding figure.** To be measured.

**Recomputed by.** `glm_universal.reasoning.wiring_availability.measure`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 23 December 2026 by the development round of Phase 479 (directives D7 and D13): the wiring of the supplied VNA traces, the supplied audio and puzzle inputs, the wiring census repair and the availability check are pre-registered here before any code, test, stored report or intake edit of this round.*

## 0. What this document is

A **pre-registration** for one wiring round. The owner's instruction of 23 December 2026 asks for a round of wiring work on the VNA and audio/puzzle items, plus a good check on how everything else is plugged in and whether it is available to the GLM.

The two queued items are:

* **`formula_wheel`, Priority 2.** The owner supplied three calibrated VNA S11(f) files in `source_material/ToDo/formula_wheel/`: `short.s1p`, `delay_short.s1p` and `ring slot measured.s1p`. The intake record says the Priority 2 data gap is closed and the blind-ranking wiring is queued. This round wires the three traces into the GLM as an exact read-only instrument. It does not write a blind ranking score, does not de-embed, and claims no measured RF validation.
* **`rgb_study`, audio and puzzle inputs.** The owner supplied `kittenstrike1-quothello-therequot-158832.mp3` in `source_material/ToDo/rgb_study/` and named `source_material/done/hiding_in_floats/elf/puzzles.csv` for the puzzle rows. This round wires both inputs into the GLM as an exact read-only `inputs` topic of `rgb working`. It parses MPEG frame headers only (no PCM decode, no `.wav` file written) and checks the puzzle rows against the Step 41 stored row lengths.

The third part is the **availability check**. `toolbox.wiring_census()` requires every reasoning module to be reached from the answering path or declared measurement-only in `MEASUREMENT_ONLY`; `test_connected_two.py` asserts zero undeclared modules and zero stale declarations. On the current tree the census reads 382 reasoning modules: 306 reached, 59 declared, **17 undeclared** and **1 stale declaration** (`hidden_memory`). This round declares the 17 with truthful reasons, removes the stale declaration, and adds a GLM answer surface `wiring availability` with the exact census of tools, phrase openings, study `recomputed_by` names, intake `glm_use` records and reasoning reach.

The baseline on the current tree, measured before any edit in this round:

| measure | baseline |
|---|---|
| supplied VNA files | `short.s1p` 14,037 bytes, SHA-256 `b1b77b240976102c…b6029d78`, 201 points; `delay_short.s1p` 18,331 bytes, SHA-256 `ddb0a75da7872675…3efaa8e67`, 201 points; `ring slot measured.s1p` 10,103 bytes, SHA-256 `d916949bdcce147e…9aad20f4d`, 101 points; all `# GHz S RI R 50.0`; first frequency 75 GHz, last 110 GHz (`delay_short`, `short`) or 109.9999999992 GHz (`ring slot`) |
| VNA exact figures before wiring | `short.s1p`: all 201 points are exactly `-1 + 0j`; `delay_short.s1p`: 103 points with exact squared magnitude below 1 and 98 above 1 (decimal rounding at 12 figures); `ring slot measured.s1p`: all 101 points passive with exact squared magnitude between `60938325423925685567137/12500000000000000000000000` at `34339999999/400000000` GHz and `840489350889578362813769/1000000000000000000000000` at `13618749999/125000000` GHz |
| supplied audio input | `kittenstrike1-quothello-therequot-158832.mp3`, 43,467 bytes, SHA-256 `4fd527d163cbb492…b3305cf5`, no ID3v2 tag, no Xing/Info header, `LAME3.100` at byte 36; MPEG-1 Layer III, 256 kbps, 44,100 Hz, joint stereo (2 channels), 52 frames of 835 or 836 bytes summing to 43,467 bytes, 0 skipped bytes, 59,904 frame samples |
| supplied puzzle input | `source_material/done/hiding_in_floats/elf/puzzles.csv`, 416,612 bytes, SHA-256 `b0c70d849eca078a…724500428`, 1,000 rows, columns `id, starting_values, targets, value_limit, registers`; 3,513 starting tokens plus 26,902 target tokens = 30,415 tokens |
| stored Step 41 puzzle streams | 1,000 streams in each of the two views `ordinal_value_address` and `row_local_gap_address`, 30,415 tokens each; per-row lengths equal the 1,000 puzzle rows' `starting_values` + `targets` lengths |
| tools | 102 tools, 234 English openings, 83 tools with at least one opening (19 reachable only by typing `tool <name>`); 102/102 tool modules import; 90 unique tool study refs, 90/90 exist |
| studies | 355 manifests; `recomputed_by` holds at least one dotted name and all of them resolve in 328 manifests; 27 have no dotted name (hand-written argument or nothing to recompute); 0 unresolved names |
| intake | 66 records: 35 absorbed, 14 closed, 5 tested, 5 Lean written, 4 study drafted, 3 triaged; `glm_use`: 26 pass, 40 none; 17 records in ToDo, 3 never run through the GLM (`formula_wheel`, `lean_recovery`, `lean_to_add`) |
| reasoning wiring census | 382 modules: 306 reached, 59 declared, 17 undeclared (`derive_dashboard`, `derive_facade`, `derive_tasks`, `dialogue_rest`, `dialogue_rest_tasks`, `dynamic_plan`, `fabrication_plan`, `item_depth`, `leech_class_map`, `machine_composition`, `machine_dynamics`, `method_discovery`, `physical_plan`, `residue_anchor`, `route_assembly`, `yaml_tag_tasks`, `yaml_tags`), 1 stale declaration (`hidden_memory`) |
| live harvest | 1,869 records: 45 prose, 534 YAML including 355 study manifests, 87 derivations, 1,290 non-prose non-YAML records |

Adding this study's manifest adds one `yaml` record to the live harvest, so the harvest becomes 1,870 records (45 prose, 535 YAML including 356 study manifests, 87 derivations, 1,290 structured). This round levels the language pins and stored reports to those counts, as Phase 478 did for its own manifest.

## 1. What the round takes

**Taken:**

* an exact read-only reader `reasoning/formula_wheel_vna.py` for the three supplied Touchstone `.s1p` files: file bytes and SHA-256, option line, strict frequency order, exact `Fraction` values, exact squared magnitudes and normalized impedance, the short check, and a statement that only the files' own numbers are read;
* the GLM surface for it: `tool formula wheel vna`, English openings, and a passing `intake use formula_wheel` record;
* an exact read-only reader `reasoning/rgb_inputs.py` for the supplied audio file and puzzle CSV: bytes and SHA-256, parsed MPEG-1 Layer III frame headers, frame and sample counts, exact frame duration, puzzle row count and token counts, and exact verification of the 1,000 puzzle row lengths against both Step 41 stored views;
* the `inputs` topic of `rgb working` (`content_answer("inputs")`, `content_text("inputs", ...)`, `tool rgb working inputs`, `tools rgb-working inputs`), English openings, and a passing `intake use rgb_study` record;
* repair of the wiring census: the 17 undeclared reasoning modules declared in `MEASUREMENT_ONLY` with reasons that name what each module is for, and the stale `hidden_memory` declaration removed;
* `reasoning/wiring_availability.py` and `tool wiring availability` (with English openings): the exact availability census of tools, openings, study `recomputed_by` names, intake records and `glm_use`, and the reasoning wiring census;
* leveling of the language pins and the 12 stored language reports to the 1,870-record harvest; dated records; focused tests; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check`.

**Not taken:** editing a supplied file (the three `.s1p` files, the mp3, `puzzles.csv`, the supplied scripts and working JSON stay byte-identical); running or importing a supplied script; retaking a stored measurement; decoding the mp3 to PCM or writing a `.wav`; de-embedding the VNA traces or writing a blind ranking score; claiming measured RF validation; claiming a universal RGB semantic metric; held checks; timing, RSS, throughput, latency or benchmark claims; Lean verification; editing a label, the iron catch test (`55.84` against `55.845`, D-021), a calibration gate G1–G3 or a hold.

## 2. The marks, declared before any code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **R1** | VNA files read exactly | all three `.s1p` files read with no write; recorded byte sizes and SHA-256 unchanged before and after; option line `# GHz S RI R 50.0`; 201 / 201 / 101 points; frequencies strictly increasing; every value an exact `Fraction`; `short.s1p` has 201/201 points exactly `-1 + 0j`; `ring slot measured.s1p` has 101/101 passive points and exact minimum and maximum squared magnitude; no float site in the module | to be measured |
| **R2** | VNA reaches the GLM | `tool formula wheel vna` answers with 201 / 201 / 101 points and the exact short count; the English question `what do the supplied VNA traces show` through `GLM.py -q` exits 0 and names the three files; the tool is in the catalogue with this study; `intake use formula_wheel` records a passing run; no RF validation or blind ranking is claimed | to be measured |
| **R3** | audio input read exactly | the supplied mp3 snapshot (43,467 bytes, SHA-256 `4fd527d1…5cf5`) is unchanged; no ID3v2, Xing or Info tag found; every one of the 52 frames parses as MPEG-1 Layer III, 256 kbps, 44,100 Hz, joint stereo (2 channels), length 835 or 836 bytes, summing to 43,467 with 0 skipped bytes; 59,904 frame samples and exact duration 1664/1225 s; no PCM decode, no `.wav` file created, no float site in the module | to be measured |
| **R4** | puzzle input verified exactly | the supplied `puzzles.csv` snapshot (416,612 bytes, SHA-256 `b0c70d84…0428`) is unchanged; 1,000 rows; 3,513 starting tokens + 26,902 target tokens = 30,415 tokens; per-row `starting_values` + `targets` lengths equal the stored Step 41 stream lengths in 1,000 of 1,000 rows for both `ordinal_value_address` and `row_local_gap_address`, 30,415 tokens each; no supplied script run | to be measured |
| **R5** | inputs reach the GLM | `content_answer("inputs")` and `tool rgb working inputs` return the exact audio and puzzle figures with 0 float values; the English question `what audio and puzzle inputs does rgb study supply` through `GLM.py -q` exits 0; `tools rgb-working inputs` works; `intake use rgb_study` records a passing run; the supplied bytes stay unchanged | to be measured |
| **R6** | wiring census clean | `toolbox.wiring_census()` reads 384 modules, 308 reached, 76 declared, `undeclared == []` and `stale_declarations == []`; the 17 former undeclared modules are declared with reasons of more than 20 characters; `hidden_memory` is no longer declared; `test_connected_two.py` W1 passes; `tool wiring` reports the clean census | to be measured |
| **R7** | availability check available to the GLM | `reasoning/wiring_availability.py` measures and `tool wiring availability` answers with exact counts: 104 tools (102 before plus `formula wheel vna` and `wiring availability`), 104/104 tool modules import, 104/104 tool study refs exist, every phrase template names a declared tool, 356 study manifests with resolvable or hand-written `recomputed_by` counted exactly and 0 unresolved names, 66 intake records with `glm_use` pass/none counted and 17 in ToDo with 2 never run (`lean_recovery`, `lean_to_add`), and the clean reasoning census; an English question through `GLM.py -q` exits 0; tests pin the counts | to be measured |
| **R8** | harvest, records, scope and checks | live harvest reads 1,870 records (45 prose, 535 YAML including 356 study manifests, 87 derivations, 1,290 structured) with `verify_harvest` ok True, 0 failed, checked = fresh_total = 1,870, derivations rechecked 87; language pins and the 12 stored language reports are leveled to 1,870 / 535 / 356 and fresh; supplied item bytes unchanged; `INTAKE.yaml` updated only for the two use records and notes; `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md`, `reasoning/README.md` dated; focused tests pass; `study_manifest --check`, `brief --check`, `dates`, `intake check`, `git diff --check` pass; iron catch test, calibration gates and holds unchanged; no held check run; no Lean claim; commit and push; working tree clean | to be measured |

## 3. Exact protocol and controls

* **Read-only sources.** The three `.s1p` files, the mp3, `puzzles.csv`, every supplied script and every working JSON are read as bytes; a SHA-256 snapshot is taken before and after every measurement and must match; no cache or new file appears in a supplied folder.
* **Exact arithmetic.** Every numeric result is an `int` or `fractions.Fraction`; `module_float_sites` must be empty for every changed module and test file; answers carry fractions as `{"numerator": ..., "denominator": ...}` objects or plain strings and the recursive float scan finds 0 floats.
* **Refusal controls.** A missing VNA file, a malformed option line, a wrong frequency order, an unknown audio or puzzle path and an unknown `rgb working` topic are refused by name.
* **Change control.** A mutated stored Step 41 row length, a mutated puzzle row, a mutated recorded hash or a malformed frame must fail the check; tests mutate copies, never supplied files.
* **Language leveling.** The 12 stored language reports are re-taken by their own writers in dependency order (`nl_composition`, `prose_definitions`, `language_sources`, `prose_shapes`, `prose_codeblocks`, `prose_paragraphs`, `yaml_grammar`, `school_phrases`, `indefinite_integrals`, `yaml_aliases`, `yaml_nodes`, `yaml_tags`), never edited by hand; every changed test assertion is a value update only.
* **Holds and scope.** No held check is run: no corpus check, cache census, pinned take or sign-off gate. The iron catch test stays exactly as declared (`55.84` against `55.845`, D-021); no label is edited; `SCALE_CALIBRATION_STUDY.md` gates G1–G3 stay paused; `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched.

## 4. Lean obligations

No Lean file is named in this round. The work is read-only exact wiring of supplied data and a census over existing Python surfaces. No Lean verification is claimed.

## 5. What this round does not do

* It does not write a blind ranking score for `formula_wheel`, does not de-embed the VNA traces and does not claim measured RF validation.
* It does not decode the mp3 to PCM, write a `.wav` file, or rerun any supplied RGB script or stored measurement.
* It does not claim that the RGB colour metric is a universal semantic distance, and it makes no timing, RSS, throughput, latency, PIL, image, audio-format, replay or benchmark claim.
* It does not wire every `tools` command-line module into the query path: it records the exact reach and names every measurement-only module with its reason.
* It does not run any held check, release a hold, edit a label or claim Lean verification.

## 6. The next upcoming development tasks, and the benefit note

**Next upcoming tasks after this round:**

1. **Owner items, parked in `WORK.yaml` and the intake ledger:** calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; the owner-side Lean build (Q-003) and standing-check release (Q-002); `HISTORY_RECORDED_NOW_V4_STUDY` wording layer; `cent_compiler_v12/tests`; holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
2. **`formula_wheel` Priority 2:** now that the three calibrated VNA traces are read by the GLM, a later pre-registered round can take up a blind ranking that never sees the physical figures, with held-out frequencies and a filled `glm_score` column; until then no RF validation or blind score is claimed.
3. **`rgb_study`:** the supplied audio and puzzle inputs are now reachable; retakes, PCM decoding, images and benchmarks stay open and need their own pre-registered rounds.
4. **Any new development task:** only when the owner or the queue names it; extend the Stepwise gap probe only if a later multi-step change needs a declared case.

**Benefit note.** The GLM can now answer direct questions about the three supplied VNA traces and the supplied audio and puzzle inputs from exact, hash-checked reads, instead of only carrying studies about them. The wiring census is clean again, and one query returns the exact availability picture of the machine: which tools exist, which have English openings, which studies name recomputable functions, which supplied items were run through the GLM, and which modules are measurement-only.
