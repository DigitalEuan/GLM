"""``formula_wheel`` split (D-008): four exact layers and the envelope schema.

Created 17 December 2026 (Phase 332).  Last altered 18 December 2026
(Phase 333: the read-only test snapshots the whole supplied folder and
checks that loading writes no bytecode cache).  The marks are those of
``studies/FORMULA_WHEEL_LAYERS_STUDY.md``.
"""

from __future__ import annotations

from pathlib import Path

from glm_universal import constants
from glm_universal.data_objects import physics as physics_data
from glm_universal.engineering import formula_wheel_adapter as fwa
from glm_universal.engineering import study
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


def test_reference_protocol_and_source_are_the_supplied_ones():
    report = fwa.layers_report()
    ref = report["layers"]["reference"]
    assert report["holds"] is True
    assert report["held"] == report["of"] == 41
    assert report["cases"] == 41 and report["wheels"] == 10
    assert ref["protocol_hash"] == fwa.FORMULA_PROTOCOL_HASH
    assert ref["protocol_hash"] in study.KNOWN_PROTOCOL_HASHES
    assert ref["source_sha256"] == fwa.SOURCE_SHA256
    assert ref["protocol_hash_matches_record"] is True
    assert ref["source_sha256_matches_record"] is True
    assert ref["cases_match_local_transcription"] is True
    assert ref["source_unchanged"] is True
    for policy in ("si", "explicit"):
        row = ref["policies"][policy]
        assert row == {"cases": 41, "dimensional_correct": 41,
                       "derivation_correct": 41, "errors": 0}


def test_four_layers_agree_with_their_exact_counts():
    report = fwa.layers_report()
    layers = report["layers"]
    assert tuple(layers) == fwa.LAYERS
    ext10 = layers["ext10"]
    assert ext10["cases"] == 41
    assert ext10["held"] == 29
    assert ext10["agrees"] == 41
    assert ext10["mismatches"] == []
    rank = layers["ext10_rank_ptc"]
    full = layers["golay_leech"]
    mismatches = [
        "W4-02", "W5-03", "W6-01", "W6-02", "W7-01",
        "W7-02", "W8-03", "W9-03", "W10-02", "W10-03",
    ]
    assert rank["held"] == full["held"] == 19
    assert rank["agrees"] == full["agrees"] == 31
    assert rank["mismatches"] == full["mismatches"] == mismatches
    assert full["carriers_checked"] == full["carriers_round_trip"] == 40
    assert all(len(row["difference_coordinates"]) > 0
               for row in full["rows"] if not row["held"])
    for row in full["rows"]:
        if row["held"]:
            assert row["failing_planes"] == []
        else:
            assert row["failing_planes"]
        assert row["depth"] >= 1 and row["offset"] >= 1


def test_evidence_schema_has_eleven_fields_and_checks_existing_hashes():
    checked = study.validate_evidence_envelopes()
    assert checked["ok"] is True
    assert checked["fields"] == 11
    assert checked["checked"] == 4
    envelopes = study.evidence_envelopes()
    assert [set(env) for env in envelopes] == [
        set(study.EVIDENCE_FIELDS) for _ in envelopes]
    for env in envelopes:
        assert env["protocol_hash"] == study.PROTOCOL_HASHES[env["claim_id"]]
        assert env["protocol_hash"] in study.KNOWN_PROTOCOL_HASHES
        assert len(env["input_hash"]) == 64
        assert env["execution_status"] == "completed"
    bad = dict(envelopes[0])
    del bad["input_hash"]
    result = study.validate_evidence_envelope(bad)
    assert result["ok"] is False
    assert any("missing fields" in error for error in result["errors"])
    wrong = dict(envelopes[0])
    wrong["protocol_hash"] = "0" * 64
    result = study.validate_evidence_envelope(
        wrong, study.PROTOCOL_HASHES["ENG-WHEELS"])
    assert result["ok"] is False
    assert any("does not match" in error for error in result["errors"])
    result = study.validate_evidence_envelope(wrong)
    assert result["ok"] is False
    assert any("known existing protocol hashes" in error
               for error in result["errors"])


def test_tool_route_and_exactness():
    got = run_tool("tool formula wheel layers")
    assert got.ok, got.text
    assert "41 cases in 10 wheels" in got.text
    assert "19/41" in got.text and "31/41" in got.text
    assert got.figures["cases"] == 41
    assert got.figures["reference_si_dimensional"] == 41
    assert got.figures["raw_ext10_agree"] == 41
    assert got.figures["rank_ptc_held"] == 19
    assert got.figures["rank_ptc_agree"] == 31
    assert got.figures["full_held"] == 19
    assert got.figures["carriers_round_trip"] == 40
    assert tool_named("formula wheel layers") is not None
    refused = run_tool("tool formula wheel layers extra")
    assert not refused.ok and "refused" in refused.text
    assert phrase_tool("run the formula wheel layers study") == (
        "tool formula wheel layers")
    assert exactness.module_float_sites(Path(fwa.__file__)) == {}
    assert not exactness.module_certain_float_divisions(Path(fwa.__file__))
    assert exactness.module_float_sites(Path(study.__file__)) == {}
    assert not exactness.module_certain_float_divisions(Path(study.__file__))


def _snapshot(root: Path):
    return {str(path.relative_to(root)):
            (path.read_bytes() if path.is_file() else None)
            for path in root.rglob("*")}


def test_adapter_is_read_only():
    source = constants.source_material_item(fwa.SOURCE_NAME)
    folder = source.parent
    register = physics_data._DATA
    fwa.load_reference.cache_clear()
    before = (_snapshot(folder), register.read_bytes())
    fwa.layers_report()
    after = (_snapshot(folder), register.read_bytes())
    assert before == after
    assert not (folder / "__pycache__").exists()
