"""Tests for the Phase 479 wiring round (WIRING_ROUND_STUDY, marks R1-R8).

The supplied VNA S11(f) traces, the supplied audio and puzzle inputs, their
GLM surfaces, the repaired reasoning wiring census and the availability
census.  Supplied bytes are read only; mutations are made on temporary copies.

*Created 23 December 2026 (Phase 479).*
*Last altered 2 January 2027 (Phase 619 pre-registration): the new study manifest `GROUP_BLOCK_DERIVATION_STUDY.yaml` adds one manifest with a resolvable report name, so the study pins follow the live census (402 manifests to 403, 369 resolvable names to 370, 33 no-name manifests stays 33); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 618 pre-registration): the new study manifest `RETURNS_DERIVATION_STUDY.yaml` adds one manifest with a resolvable report name, so the study pins follow the live census (401 manifests to 402, 368 resolvable names to 369, 33 no-name manifests stays 33); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 617 pre-registration): the new study manifest `RUNG_COUNT_DERIVATION_STUDY.yaml` adds one manifest with a resolvable report name, so the study pins follow the live census (400 manifests to 401, 367 resolvable names to 368, 33 no-name manifests stays 33); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 616 pre-registration): the new study manifest `DIMENSION_DERIVATION_STUDY.yaml` adds one manifest with a resolvable report name, so the study pins follow the live census (399 manifests to 400, 366 resolvable names to 367, 33 no-name manifests stays 33); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 615 pre-registration): the new study manifest `TYPED_PLANNER_ORDINARY_STUDY.yaml` adds one manifest with a resolvable report name, so the study pins follow the live census (398 manifests to 399, 365 resolvable names to 366, 33 no-name manifests stays 33); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 614): the supplied Hypostatic abstraction proposal `hypostatic_abstraction_1` is filed in the intake and triaged, so the intake pins follow the live census (70 records, 39 GLM uses, 19 ToDo, 3 never run); no study, reasoning-module, tool, opening or code count changes.*
*Last altered 2 January 2027 (Phase 613 measurement): `WIDER_DERIVATION_STUDY` gains a resolvable report name and the two new reasoning modules are declared measurement-only, so the pins follow the live census (398 manifests with 365 resolvable names and 33 no-name manifests; 405 reasoning modules with 315 reached and 90 declared); no tool, opening or intake count changes.*
*Last altered 2 January 2027 (Phase 613): the new study manifest `WIDER_DERIVATION_STUDY.yaml` has a hand-written recomputed_by with no dotted report name, so the study pins follow the live census (397 manifests to 398, 364 resolvable names stays 364, 33 no-name manifests to 34); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 612): the new study manifest `DEFINITION_SHAPE_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (396 manifests to 397, 363 resolvable names to 364); no tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 611): the new study manifest `DEFINITION_HYGIENE_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (395 manifests to 396, 362 resolvable names to 363); no tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 610): the new study manifest `GRADE_RANKED_DEFINE_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (394 manifests to 395, 361 resolvable names to 362); no tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 609): the new study manifest `WIDE_GLOSSARY_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (393 manifests to 394, 360 resolvable names to 361); no tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 608): the new study manifest `DEFINITION_GRADE_TWO_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (392 manifests to 393, 359 resolvable names to 360); no tool, opening, intake or reasoning-module count changes.*
*Last altered 2 January 2027 (Phase 607): the new study manifest `CONTEXT_JOIN_READING_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (391 manifests to 392, 358 resolvable names to 359); no tool, opening, intake or reasoning-module count changes.*
*Last altered 1 January 2027 (Phase 606): the new study manifest `LANGUAGE_PIN_LEVEL_TWO_STUDY.yaml` has a hand-written recomputed_by with no dotted report name, so the study pins follow the live census (390 manifests to 391, 358 resolvable names stays 358, 32 no-name manifests to 33); no reasoning-module, tool, opening or intake count changes.*

*Last altered 1 January 2027 (Phase 605): the new study manifest `HARVEST_COUNT_DRIFT_TWO_STUDY.yaml` has a hand-written recomputed_by with no dotted report name, so the study pins follow the live census (389 manifests to 390, 358 resolvable names stays 358, 31 no-name manifests to 32); the changed `reasoning/nl_composition_tasks.py` is not a new reasoning module, so the module counts do not change.*

*Last altered 1 January 2027 (Phase 603): the new study manifest `TAX_SHELL_ASSIGNMENT_STUDY.yaml` has a hand-written recomputed_by with no dotted report name, so the study pins follow the live census (388 manifests to 389, 358 resolvable names stays 358, 30 no-name manifests to 31); no code, tool, opening, intake or reasoning-module count changes.*

*Last altered 1 January 2027 (Phase 602): the new study manifest `TAX_PAIR_SPECTRUM_STUDY.yaml` has a hand-written recomputed_by with no dotted report name, so the study pins follow the live census (387 manifests to 388, 358 resolvable names stays 358, 29 no-name manifests to 30); no code, tool, opening, intake or reasoning-module count changes.*

*Last altered 1 January 2027 (Phase 599): the new study manifest `TAX_READING_STUDY.yaml` has a resolvable report name, so the study pins follow the live census (386 manifests to 387, 357 resolvable names to 358, 29 no-name manifests stays 29); the changed `reasoning/tax_medium.py` is already declared measurement-only and the new `tests/test_tax_reading.py` is not a reasoning module or tool, so the tool, opening, intake and reasoning-module counts do not change.*
*Last altered 1 January 2027 (Phase 598): `TAX_MEDIUM_ASSIGNMENT_STUDY` gains a resolvable report name and the new cold `reasoning/tax_medium.py` is declared measurement-only, so the pins follow the live census (386 manifests with 357 resolvable names and 29 no-name manifests; 403 reasoning modules with 315 reached and 88 declared); the changed `runtime/toolbox.py` is not a reasoning module or tool, so the tool, opening, intake and study-ref counts do not change.*
*Last altered 1 January 2027 (pre-registration draft): the new study manifest `TAX_MEDIUM_ASSIGNMENT_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (385 manifests to 386, 356 resolvable names stays 356, 29 no-name manifests to 30); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 1 January 2027 (Phase 596): `TAX_INDEX_LAW_STUDY` gains a resolvable report name and the new cold `reasoning/tax_index.py` is declared measurement-only, so the pins follow the live census (385 manifests with 356 resolvable names and 29 no-name manifests; 402 reasoning modules with 315 reached and 87 declared); the changed `runtime/toolbox.py` is not a reasoning module or tool, so the tool, opening, intake and study-ref counts do not change.*
*Last altered 1 January 2027 (pre-registration draft): the new study manifest `TAX_INDEX_LAW_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (384 manifests to 385, 355 resolvable names stays 355, 29 no-name manifests to 30); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 1 January 2027 (Phase 593): `FRAME_THREE_PLUS_ONE_FULL_STUDY` gains a resolvable report name, so the study pins follow the live census (384 manifests with 355 resolvable names and 29 no-name manifests); the changed `reasoning/frame_three_plus_one.py` and the new `tests/test_frame_three_plus_one_full.py` are not reasoning modules or tools, so those counts do not change.*
*Last altered 1 January 2027 (pre-registration draft): the new study manifest `FRAME_THREE_PLUS_ONE_FULL_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (383 manifests to 384, 354 resolvable names stays 354, 29 no-name manifests to 30); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 1 January 2027 (Phase 585): `tool prime checkpoint` wires `reasoning/prime_checkpoint.py` (the I3 help round of thermal_drift_study_v2) with four phrase openings; the pins follow the live census (108 tools, 95 study refs, 270 openings over 89 tools, 381 manifests with 352 resolvable and 29 no-name, 69 intake records with 30 GLM-use passes and 19 ToDo, 400 reasoning modules with 314 reached and 86 declared).*
*Last altered 1 January 2027 (Phase 575): `RULE_DEMO_CONVERSATION_STUDY` gains a resolvable report name, so the study pins follow the live census (380 manifests with 352 resolvable names and 28 no-name manifests); the changed `reasoning/rule_induction_demos.py` and `runtime/conversation.py` and the new `runtime/rule_demo_question.py` are not reasoning modules and the tool, opening, intake and reasoning-module counts do not change.*
*Last altered 1 January 2027 (pre-registration draft): the new study manifest `RULE_DEMO_CONVERSATION_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (379 manifests to 380, 351 resolvable names stays 351, 28 no-name manifests to 29); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 1 January 2027 (Phase 572): `QUOTED_RECORDER_STUDY` gains a resolvable report name, so the study pins follow the live census (379 manifests with 351 resolvable names and 28 no-name manifests); the changed `quoted_measurements.py` and `__init__.py` and the new `runtime/quoted_recorder.py` are not reasoning modules and the tool, opening, intake and reasoning-module counts do not change.*
*Last altered 1 January 2027 (pre-registration draft): the new study manifest `QUOTED_RECORDER_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (378 manifests to 379, 350 resolvable names stays 350, 28 no-name manifests to 29); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 1 January 2027 (Phase 569): `EVIDENCE_KIND_STUDY` gains a resolvable report name, so the study pins follow the live census (378 manifests with 350 resolvable names and 28 no-name manifests); the changed `runtime/evidence.py` and the new `runtime/evidence_kind.py` are not reasoning modules and the tool, opening, intake and reasoning-module counts do not change.*
*Last altered 1 January 2027 (pre-registration draft): the new study manifest `EVIDENCE_KIND_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (377 manifests to 378, 349 resolvable names stays 349, 28 no-name manifests to 29); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 1 January 2027 (Phase 566): `EVIDENCE_CLI_RESULT_STUDY` gains a resolvable report name, so the study pins follow the live census (377 manifests with 349 resolvable names and 28 no-name manifests); the new `runtime/evidence_cli.py` and `runtime/evidence_cli_result.py` are not reasoning modules and the tool, opening, intake and reasoning-module counts do not change.*
*Last altered 1 January 2027 (pre-registration draft): the new study manifest `EVIDENCE_CLI_RESULT_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (376 manifests to 377, 348 resolvable names stays 348, 28 no-name manifests to 29); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 1 January 2027 (Phase 563): `SCALAR_WEDGE_TIE_STUDY` gains a resolvable report name, so the study pins follow the live census (376 manifests with 348 resolvable names and 28 no-name manifests); the new `wheels/scalar_wedge_tie.py` and `runtime/scalar_wedge_tie_report.py` are not reasoning modules and the tool, opening, intake and reasoning-module counts do not change.*
*Last altered 1 January 2027 (pre-registration draft): the new study manifest `SCALAR_WEDGE_TIE_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (375 manifests to 376, 347 resolvable names stays 347, 28 no-name manifests to 29); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 560): `SCALAR_WEDGE_READOUT_STUDY` gains a resolvable report name, so the study pins follow the live census (375 manifests with 347 resolvable names and 28 no-name manifests); the new `wheels/scalar_wedge_readout.py` and `runtime/scalar_wedge_readout_report.py` are not reasoning modules and the tool, opening, intake and reasoning-module counts do not change.*
*Last altered 31 December 2026 (pre-registration draft): the new study manifest `SCALAR_WEDGE_READOUT_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (374 manifests to 375, 346 resolvable names stays 346, 28 no-name manifests to 29); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 557): `SCALAR_WEDGE_SKIP_STUDY` gains a resolvable report name, so the study pins follow the live census (374 manifests with 346 resolvable names and 28 no-name manifests); the new `wheels/scalar_wedge_skip.py` and `runtime/scalar_wedge_skip_report.py` are not reasoning modules and the tool, opening, intake and reasoning-module counts do not change.*
*Last altered 31 December 2026 (pre-registration draft): the new study manifest `SCALAR_WEDGE_SKIP_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (373 manifests to 374, 345 resolvable names stays 345, 28 no-name manifests to 29); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 555): `SCALAR_WEDGE_STUDY` gains a resolvable report name and the new intake item `cliffordnet_2601_06793` has a passing GLM use, so the pins follow the live census (373 manifests with 345 resolvable names and 28 no-name manifests; 68 intake records with 4 triaged, 29 GLM-use pass, 39 without use, 18 ToDo and the never-run backlog back to 2); the new `wheels/scalar_wedge.py` and `runtime/scalar_wedge_report.py` are not reasoning modules and the tool, opening and reasoning-module counts do not change.*
*Last altered 31 December 2026 (pre-registration draft): the new study manifest `SCALAR_WEDGE_STUDY.yaml` adds one manifest with no dotted report name, so the study pins follow the live census (372 manifests to 373, 344 resolvable names stays 344, 28 no-name manifests to 29); no code, tool, opening, intake or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 553): the new study manifest `QUOTED_GUARD_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (371 manifests to 372, 343 resolvable names to 344); the new `runtime/quoted_guard.py` report is not a reasoning module and the tool, opening and intake counts do not change.*
*Last altered 31 December 2026 (Phase 552): the new study manifest `EVIDENCE_ENGINEERING_COLUMN3_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (370 manifests to 371, 342 resolvable names to 343); the new `runtime/evidence_column3_engineering.py` report is not a reasoning module and the tool, opening and intake counts do not change.*
*Last altered 31 December 2026 (Phase 551): the new study manifest `EVIDENCE_COLUMN3_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (369 manifests to 370, 341 resolvable names to 342); the new `runtime/evidence_column3.py` report is not a reasoning module and the tool, opening and intake counts do not change.*
*Last altered 31 December 2026 (Phase 550): the new study manifest `CONTEXT_OSCILLATOR_READING_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (368 manifests to 369, 340 resolvable names to 341); no tool, opening, intake or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 549): the new study manifest `CONTEXT_SOURCE_READING_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (367 manifests to 368, 339 resolvable names to 340); no tool, opening, intake or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 548): the new study manifest `CONTEXT_ENERGY_STUDY.yaml` adds one manifest and one resolvable name, so the study pins follow the live census (366 manifests to 367, 338 resolvable names to 339); no tool, opening, intake or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 547): `tool mog cube` wires the MOG cube 3D study `MOG_CUBE_3D_STUDY` with five English phrase openings; the pins follow the live census (107 tools, 94 study refs, 266 openings over 88 tools, 399 reasoning modules with 313 reached and 86 declared); the manifest and intake counts do not change.*
*Last altered 31 December 2026 (Phase 546): the MOG cube 3D study `MOG_CUBE_3D_STUDY` adds one manifest and one resolvable name, so the study pins follow the live census (365 manifests to 366, 337 resolvable names to 338); the read-only `substrate/mog_cube.py` is not a reasoning module and the tool, opening and reasoning-module counts do not change.*
*Last altered 31 December 2026 (Phase 545): `formula_wheel` advances from study drafted to tested after its four named tests pass (script, ranking 10, operators 21, adapter 5), so the intake stage pins follow the live ledger (study drafted 2, tested 1, Lean written 11); no tool, opening, study-manifest or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 544): `attention` and `hidden_memory` advance from tested to Lean written on their newly written audited Lean files (`Attention`, `HiddenMemory`), so the intake stage pins follow the live ledger (tested 0, Lean written 11); no tool, opening, study-manifest or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 542): `erdos_lefttosolve_study` advances from tested to Lean written as owed no Lean against the closed study `ERDOS_LANE_A_STUDY`, so the intake stage pins follow the live ledger (tested 2, Lean written 9); no tool, opening, study-manifest or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 541): `HISTORY_RECORDED_NOW_V4_STUDY` advances from tested to Lean written on its four existing audited Lean files (`ConnectedMachine`, `HigherLattices`, `NowReceipt`, `ZeroStorageV5`), so the intake stage pins follow the live ledger (tested 3, Lean written 8); no tool, opening, study-manifest or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 540): `dimensions_aristotle` advances from tested to Lean written after its four supplied Lean modules are installed in the tree and imported by `AxiomAuditAll.lean`, so the intake stage pins follow the live ledger (tested 4, Lean written 7); no tool, opening, study-manifest or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 539): `catenary_hodge_package` advances from tested to Lean written, so the intake stage pins follow the live ledger (tested 5, Lean written 6); no tool, opening, study-manifest or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 538): `HISTORY_RECORDED_NOW_V4_STUDY` advances from study drafted to tested, so the intake stage pins follow the live ledger (study drafted 3, tested 6); no tool, opening, study-manifest or reasoning-module count changes.*
*Last altered 31 December 2026 (Phase 537): more English phrase openings reach `tool rule demos` (261 openings over 87 tools); no tool, study, manifest or reasoning module count changes.*
*Last altered 30 December 2026 (Phase 514): the intake pins follow the ledger after the supplied `landauer_thermal_study` package is adopted at received (67 records, 18 ToDo, never-run 3); the phrase-opening pin follows the live toolbox (245); the reasoning census pins follow the live census (398 modules, 311 reached, 87 declared measurement-only after the eleven new modules are declared).*
*Last altered 30 December 2026 (Phase 515): the supplied Landauer thermal study is absorbed (`tool landauer [optimal]`, 105 tools, 92 study refs, 364 manifests, 399 reasoning modules with 312 reached, 87 declared, 0 undeclared); the ledger pins follow the live ledger (67 records, 36 absorbed, 28 GLM-use pass, 17 ToDo, never-run 2).*
*Last altered 30 December 2026 (Phase 516): `tool landauer` also takes `access` and `noise`, and nine English phrase openings reach the tool; the phrase-opening pin follows the live toolbox (254 openings, 86 tools with an opening).*
*Last altered 30 December 2026 (Phase 517): `tool rule demos` wires the rule-induction demonstration reader with four English phrase openings and its study `RULE_INDUCTION_DEMOS_STUDY`; the pins follow the live census (106 tools, 93 study refs, 258 openings over 87 tools, 365 manifests with 337 resolvable, 399 reasoning modules with 313 reached and 86 declared).*
*Last altered 29 December 2026 (T12 batch 12): the reasoning census rises from 385 to 386 modules and from 309 to 310 reached after `reasoning/typed_turns.py` is added (T9 Stage 1); the pins follow the live census.*
*Last altered 28 December 2026 (T12 bookkeeping): the study-manifest census rises from 362 to 363 after the new study manifest is added; the pins follow the live census.*
*Last altered 23 December 2026 (Phase 487): the study-manifest census rises from 361 to 362 after COLOUR_CONVERSATION_FULL_STUDY.yaml is added (335 with resolvable names, 27 with none); no tool, opening or intake count changes.*
*Last altered 23 December 2026 (Phase 486): the study-manifest census rises from 360 to 361 after COLOUR_ROUTE_STUDY.yaml is added (334 with resolvable names, 27 with none); no tool, opening or intake count changes.*
*Last altered 23 December 2026 (Phase 485): the study-manifest census rises from 359 to 360 after COLOUR_CONVERSATION_STUDY.yaml is added (333 with resolvable names, 27 with none); no tool, opening or intake count changes.*
*Last altered 23 December 2026 (Phase 484): the study-manifest census rises from 358 to 359 after COLOUR_ASK_POOL_STUDY.yaml is added (332 with resolvable names, 27 with none); no tool, opening or intake count changes.*
*Last altered 23 December 2026 (Phase 483): the study-manifest census rises from 357 to 358 after COLOUR_ASK_READ_STUDY.yaml is added (331 with resolvable names, 27 with none); no tool, opening or intake count changes.*
*Last altered 23 December 2026 (Phase 482): the study-manifest census rises from 356 to 357 after COLOUR_ASK_STUDY.yaml is added (330 with resolvable names, 27 with none); no tool, opening or intake count changes.*
"""
from __future__ import annotations

import csv
import io
import json
import tempfile
from pathlib import Path

from glm_universal import tools
from glm_universal.reasoning import exactness
from glm_universal.reasoning import formula_wheel_vna as fv
from glm_universal.reasoning import rgb_inputs as ri
from glm_universal.reasoning import rgb_working as rw
from glm_universal.reasoning import wiring_availability as wa
from glm_universal.runtime import toolbox as tb

ROOT = Path(__file__).resolve().parents[3]
DECLARED_17 = (
    "derive_dashboard", "derive_facade", "derive_tasks", "dialogue_rest",
    "dialogue_rest_tasks", "dynamic_plan", "fabrication_plan", "item_depth",
    "leech_class_map", "machine_composition", "machine_dynamics",
    "method_discovery", "physical_plan", "residue_anchor", "route_assembly",
    "yaml_tag_tasks", "yaml_tags",
)


def _has_float(value) -> bool:
    if isinstance(value, float):
        return True
    if isinstance(value, dict):
        return any(_has_float(item) for item in value.values())
    if isinstance(value, (list, tuple)):
        return any(_has_float(item) for item in value)
    return False


# ---------------------------------------------------------------------------
# R1-R2: the supplied VNA S11(f) traces


def test_vna_files_exact_and_unchanged():
    report = fv.measure()
    summary = report["summary"]
    assert summary["files"] == 3
    assert summary["points_total"] == 503
    assert summary["option_lines_ok"] is True
    assert summary["all_frequencies_strictly_increasing"] is True
    assert summary["all_bytes_unchanged"] is True
    assert summary["all_match_recorded"] is True
    assert summary["rf_validation_claimed"] is False
    assert summary["de_embedding_done"] is False
    assert summary["blind_ranking_score_written"] is False
    short = report["files"]["short.s1p"]
    delay = report["files"]["delay_short.s1p"]
    ring = report["files"]["ring slot measured.s1p"]
    assert short["points"] == 201 and delay["points"] == 201
    assert ring["points"] == 101
    assert short["option"] == delay["option"] == ring["option"] == "# GHz S RI R 50.0"
    assert short["bytes"] == 14037 and delay["bytes"] == 18331
    assert ring["bytes"] == 10103
    assert short["exact_minus_one_points"] == 201
    assert short["first_point"]["normalized_impedance"] == {
        "real": {"numerator": 0, "denominator": 1},
        "imag": {"numerator": 0, "denominator": 1},
    }
    assert delay["points_below_unit_magnitude"] == 103
    assert delay["points_above_unit_magnitude"] == 98
    assert delay["points_at_unit_magnitude"] == 0
    assert ring["points_positive_passive"] == 101
    assert ring["min_squared_magnitude"] == {
        "frequency_ghz": {"numerator": 34339999999, "denominator": 400000000},
        "value": {"numerator": 60938325423925685567137,
                  "denominator": 12500000000000000000000000},
    }
    assert ring["max_squared_magnitude"] == {
        "frequency_ghz": {"numerator": 13618749999, "denominator": 125000000},
        "value": {"numerator": 840489350889578362813769,
                  "denominator": 1000000000000000000000000},
    }
    assert _has_float(report["summary"]) is False


def test_vna_refusals_on_temporary_copies():
    with tempfile.TemporaryDirectory() as tmp:
        good = ROOT / "source_material" / "ToDo" / "formula_wheel" / "short.s1p"
        text = good.read_text(encoding="ascii")
        bad_option = Path(tmp) / "bad_option.s1p"
        bad_option.write_text(text.replace("# GHz S RI R 50.0", "# GHz S MA R 50.0"),
                              encoding="ascii")
        try:
            fv.read_s1p(bad_option)
            raise AssertionError("a magnitude/angle option line was accepted")
        except ValueError as exc:
            assert "unsupported Touchstone option line" in str(exc)
        unordered = Path(tmp) / "unordered.s1p"
        unordered.write_text(
            "# GHz S RI R 50.0\n75.0 -1.0 0.0\n75.0 -1.0 0.0\n",
            encoding="ascii")
        try:
            fv.read_s1p(unordered)
            raise AssertionError("a repeated frequency was accepted")
        except ValueError as exc:
            assert "strictly increasing" in str(exc)
        no_option = Path(tmp) / "no_option.s1p"
        no_option.write_text("75.0 -1.0 0.0\n", encoding="ascii")
        try:
            fv.read_s1p(no_option)
            raise AssertionError("data before the option line was accepted")
        except ValueError as exc:
            assert "option line" in str(exc)
    try:
        fv.read_s1p(Path("/nonexistent/formula_wheel_vna_missing.s1p"))
        raise AssertionError("a missing file was accepted")
    except FileNotFoundError:
        pass


def test_vna_tool_route_and_no_float():
    assert tb.phrase_tool("what do the supplied VNA traces show") == "tool formula wheel vna"
    assert tb.phrase_tool("formula wheel vna") == "tool formula wheel vna"
    tool = tb.tool_named("formula wheel vna")
    assert tool is not None and tool.module == "reasoning.formula_wheel_vna"
    assert (ROOT / tool.study).exists()
    got = tb.run_tool("tool formula wheel vna")
    assert got.ok, got.text
    assert "201 + 201 + 101 = 503" in got.text
    assert "short.s1p exact -1+0j at 201/201 points" in got.text
    assert "101/101 passive" in got.text
    assert got.figures["summary"]["all_match_recorded"] is True
    refused = tb.run_tool("tool formula wheel vna extra")
    assert refused.ok is False and "refused" in refused.text
    path = ROOT / "src" / "glm_universal" / "reasoning" / "formula_wheel_vna.py"
    assert exactness.module_float_sites(path) == {}


# ---------------------------------------------------------------------------
# R3-R5: the supplied audio and puzzle inputs


def test_audio_exact_and_tamper_controls():
    audio = ri.audio_report()
    assert audio["bytes"] == 43467
    assert audio["matches_recorded"] is True
    assert audio["bytes_unchanged"] is True
    assert audio["frames"] == 52
    assert audio["frame_lengths"] == [835, 836]
    assert audio["frame_bytes"] == 43467
    assert audio["skipped_bytes"] == 0
    assert audio["bitrates_kbps"] == [256]
    assert audio["sample_rates_hz"] == [44100]
    assert audio["channels"] == [2]
    assert audio["channel_modes"] == ["joint stereo"]
    assert audio["has_id3v2"] is False
    assert audio["has_xing"] is False
    assert audio["has_info"] is False
    assert audio["lame_offset"] == 36
    assert audio["samples"] == 59904
    assert audio["duration_seconds"] == {"numerator": 1664, "denominator": 1225}
    assert audio["pcm_decoded"] is False
    assert audio["wav_written"] is False
    assert _has_float(audio) is False
    with tempfile.TemporaryDirectory() as tmp:
        original = ri.AUDIO_PATH.read_bytes()
        mutated = bytearray(original)
        mutated[-1] ^= 0x01
        copy = Path(tmp) / "mutated.mp3"
        copy.write_bytes(bytes(mutated))
        report = ri.audio_report(path=copy)
        assert report["frames"] == 52
        assert report["matches_recorded"] is False
        truncated = Path(tmp) / "truncated.mp3"
        truncated.write_bytes(original[:-1])
        try:
            ri.audio_report(path=truncated)
            raise AssertionError("a truncated MP3 was accepted")
        except ValueError as exc:
            assert "truncated" in str(exc)
        tagged = Path(tmp) / "tagged.mp3"
        tagged.write_bytes(b"ID3" + original)
        try:
            ri.audio_report(path=tagged)
            raise AssertionError("an ID3v2-tagged file was accepted")
        except ValueError as exc:
            assert "ID3v2" in str(exc)


def test_puzzle_exact_and_mutation_controls():
    puzzle = ri.puzzle_report()
    assert puzzle["bytes"] == 416612
    assert puzzle["matches_recorded"] is True
    assert puzzle["bytes_unchanged"] is True
    assert puzzle["rows"] == 1000
    assert puzzle["starting_tokens"] == 3513
    assert puzzle["target_tokens"] == 26902
    assert puzzle["total_tokens"] == 30415
    views = puzzle["stored_step41"]["views"]
    assert set(views) == {"ordinal_value_address", "row_local_gap_address"}
    for name in views:
        assert views[name]["streams"] == 1000
        assert views[name]["matched_rows"] == 1000
        assert views[name]["tokens"] == 30415
        assert views[name]["all_rows_match"] is True
    assert puzzle["stored_step41"]["all_rows_match"] is True
    assert puzzle["supplied_scripts_run"] is False
    assert puzzle["stored_measurements_retaken"] is False
    assert _has_float(puzzle) is False
    with tempfile.TemporaryDirectory() as tmp:
        rows = list(csv.reader(io.StringIO(ri.PUZZLES_PATH.read_text(encoding="utf-8"))))
        header, first = rows[0], rows[1]
        targets = json.loads(first[2])
        targets = targets[:-1]
        first[2] = json.dumps(targets, separators=(", ", ": "))
        out = Path(tmp) / "puzzles_short.csv"
        with out.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(header)
            writer.writerow(first)
            for row in rows[2:]:
                writer.writerow(row)
        changed = ri.puzzle_report(path=out)
        assert changed["matches_recorded"] is False
        assert changed["total_tokens"] == 30414
        assert changed["stored_step41"]["views"]["ordinal_value_address"]["matched_rows"] == 999
        assert changed["stored_step41"]["all_rows_match"] is False
        bad = Path(tmp) / "bad_columns.csv"
        bad.write_text("id,value\nx,1\n", encoding="utf-8")
        try:
            ri.puzzle_report(path=bad)
            raise AssertionError("a CSV with other columns was accepted")
        except ValueError as exc:
            assert "columns" in str(exc)
        stored = json.loads(ri.STEP41_PATH.read_text(encoding="utf-8"))
        for domain in stored["domains"]:
            if domain["domain"] == "integer_puzzle_codebook":
                for view in domain["views"]:
                    if view["name"] == "ordinal_value_address":
                        view["streams"][0]["length"] += 1
        stored_copy = Path(tmp) / "step41_changed.json"
        stored_copy.write_text(json.dumps(stored), encoding="utf-8")
        changed_stored = ri.puzzle_report(step41_path=stored_copy)
        assert changed_stored["stored_step41"]["views"]["ordinal_value_address"]["matched_rows"] == 999
        assert changed_stored["stored_step41"]["all_rows_match"] is False


def test_inputs_topic_routes_and_cli():
    assert "inputs" in rw.TOPICS
    answer = rw.content_answer("inputs")
    assert answer["known"] is True and answer["refused"] is False
    assert answer["topic"] == "inputs"
    assert _has_float(answer["answer"]) is False
    text = rw.content_text("inputs", answer["answer"])
    assert text.startswith("inputs: audio ")
    assert "inputs: inputs:" not in text
    report = rw.audit()
    assert set(report["content"]) == set(rw.TOPICS)
    assert _has_float(report["content"]) is False
    assert tb.phrase_tool("what audio and puzzle inputs does rgb study supply") == "tool rgb working inputs"
    assert tb.phrase_tool("what does rgb working say about the supplied inputs") == "tool rgb working inputs"
    got = tb.run_tool("tool rgb working inputs")
    assert got.ok, got.text
    assert "52 frames" in got.text and "300415" not in got.text
    assert "1000/1000 ordinal_value_address" in got.text

    class Args:
        topic = "inputs"
        json = False

    out = io.StringIO()
    import contextlib
    with contextlib.redirect_stdout(out):
        assert tools._rgb_working(Args()) == 0
    assert "inputs: audio" in out.getvalue()
    path = ROOT / "src" / "glm_universal" / "reasoning" / "rgb_inputs.py"
    assert exactness.module_float_sites(path) == {}


# ---------------------------------------------------------------------------
# R6-R7: the wiring census and the availability census


def test_reasoning_wiring_census_is_clean():
    census = tb.wiring_census()
    assert census["undeclared"] == []
    assert census["stale_declarations"] == []
    assert census["reached"] + len(census["declared"]) == census["reasoning"]
    assert "hidden_memory" not in tb.MEASUREMENT_ONLY
    for name in DECLARED_17:
        assert name in tb.MEASUREMENT_ONLY, name
        assert len(tb.MEASUREMENT_ONLY[name]) > 20
        assert (ROOT / "src" / "glm_universal" / "reasoning" / f"{name}.py").exists()
    got = tb.run_tool("tool wiring")
    assert got.ok, got.text
    assert "undeclared" not in got.text or "0 undeclared" in got.text


def test_availability_census_and_tool_route():
    assert tb.phrase_tool("what is available to the GLM") == "tool wiring availability"
    assert tb.phrase_tool("check the wiring availability") == "tool wiring availability"
    report = wa.measure()
    tools_report = report["tools"]
    assert tools_report["count"] == 108
    assert tools_report["unique_names"] is True
    assert tools_report["modules_import"] == 108
    assert tools_report["import_failures"] == []
    assert tools_report["study_refs"] == 95
    assert tools_report["study_refs_exist"] == 95
    assert tools_report["study_refs_missing"] == []
    assert tools_report["phrase_openings"] == 270
    assert tools_report["tools_with_opening"] == 89
    assert tools_report["unmatched_templates"] == []
    studies = report["studies"]
    assert studies["manifests"] == 403
    assert studies["with_resolvable_names"] == 370
    assert studies["no_dotted_name"] == 33
    assert studies["unresolved"] == []
    intake = report["intake"]
    assert intake["records"] == 70
    assert intake["stages"] == {"absorbed": 37, "closed": 14,
                               "lean_written": 11, "study_drafted": 2,
                               "tested": 1, "triaged": 5}
    assert intake["glm_use_pass"] == 30
    assert intake["glm_use_none"] == 40
    assert intake["glm_use_fail"] == 0
    assert intake["todo"] == 19
    assert intake["todo_never_run"] == [
        "hypostatic_abstraction_1", "lean_recovery", "lean_to_add"]
    reasoning = report["reasoning"]
    assert reasoning["reasoning"] == 405
    assert reasoning["reached"] == 315
    assert len(reasoning["declared"]) == 90
    assert reasoning["undeclared"] == []
    assert reasoning["stale_declarations"] == []
    assert _has_float(report) is False
    got = tb.run_tool("tool wiring availability")
    assert got.ok, got.text
    assert "tools 108" in got.text and "undeclared 0, stale 0" in got.text
    refused = tb.run_tool("tool wiring availability extra")
    assert refused.ok is False and "refused" in refused.text
    path = ROOT / "src" / "glm_universal" / "reasoning" / "wiring_availability.py"
    assert exactness.module_float_sites(path) == {}
