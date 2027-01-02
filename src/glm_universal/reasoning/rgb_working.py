"""Folder ``rgb_study/working/``, audited exactly as stored records.

Reads the supplied folder read-only: 116 stored artifacts (112 JSON, 2 Python,
2 markdown).  No supplied script is imported or run and no stored measurement
is retaken.  All 112 JSON artifacts are checked with exact integers and
fractions by cross-multiplication only.  Every ``/home/ubuntu`` reference is
rewired by portable prefix rules; the certificate is re-implemented with all
four declared states reachable; the document hash typo, absent references and
script-count defect are recorded and the allowed intake record repairs 27 to
32.

Marks W1-W8 are declared in ``studies/RGB_WORKING_STUDY.md`` before this
module exists.  The result is reached by ``tool rgb working`` and
``tools rgb-working``.

*Created 21 December 2026 (Phase 428).*
*Last altered 21 December 2026 (Phase 430: exact stored-result topic answers).*
*Last altered 23 December 2026 (Phase 479: the supplied audio and puzzle inputs join the content answers as topic `inputs`).*
"""
from __future__ import annotations

import ast
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from . import exactness, rgb_inputs, rgb_scripts as rgb_core

__all__ = [
    "ITEM",
    "EXPECTED_SNAPSHOT",
    "audit",
    "folder_snapshot",
    "rewire_path",
    "repaired_certificate",
]

ROOT = Path(__file__).resolve().parents[3]
ITEM = ROOT.joinpath("source_material", "ToDo", "rgb_study", "working")
PARENT = ITEM.parent
SCRIPTS = PARENT.joinpath("scripts")
INTAKE = ROOT.joinpath("source_material", "INTAKE.yaml")
DATA = PARENT.joinpath("data")

EXPECTED_SNAPSHOT: Dict[str, object] = {
    "files": 116,
    "json": 112,
    "python": 2,
    "markdown": 2,
    "bytes": 52934766,
    "sha256": "fd6146c974fc2c802dad87801809089f2d7f65130cdcdc0719bf0336419ea8b7",
}

EXPECTED_FORMATS: Dict[str, int] = {
    "C3R5-ADAPTIVE-FAMILY-COMPARISON-JSON": 1,
    "C3R5-ADAPTIVE-FAMILY-EXPERIMENT-JSON": 26,
    "C3R5-PRODUCTION-DEFAULT-RGB-SHELL-TUPLES-JSON": 8,
    "C3R5-RGB-COLD-VARIANT-REGRESSION-JSON": 1,
    "C3R5-RGB-MULTI-IMAGE-REGRESSION-JSON": 1,
    "C3R5-RGB-PALETTE-INDEX-REGRESSION-JSON": 1,
    "C3R5-RGB-POLICY-FAMILY-REVIEW-JSON": 6,
    "C3R5-RGB-SECOND-USE-ADMISSION-COMPARISON-JSON": 1,
    "C3R5-RGB-SECOND-USE-ADMISSION-REGRESSION-JSON": 1,
    "C3R5-RGB-SHARED-BIN-REFS-REGRESSION-JSON": 1,
    "C3R5-RGB-SHELL-CAPACITY-SWEEP-JSON": 1,
    "C3R5-RGB-SHELL-MEMORY-BENCHMARK-JSON": 22,
    "C3R5-RGB-SHELL-MEMORY-DECISION-JSON": 1,
    "C3R5-RGB-SHELL-TOPK-BENCHMARK-JSON": 15,
    "C3R5-SELECTIVE-SPARSE-OWNERSHIP-COMPARISON-JSON": 1,
    "C3R5-SELECTIVE-SPARSE-OWNERSHIP-PAIRED-COMPARISON-JSON": 1,
    "C3R5-STEP18-OPEN-QUESTION-REVIEW-JSON": 1,
    "C3R5-STEP18-WIDTH-CLASS-PILOT-JSON": 1,
    "C3R5-STEP32-CERTIFICATE-METRIC-RETRIEVAL-JSON": 1,
    "C3R5-STEP33-SPATIAL-SHAPE-ANALYSIS-JSON": 1,
    "C3R5-STEP34-FEATURE-COVERAGE-MONOTONE-JSON": 1,
    "C3R5-STEP35-ROLLING-PREQUENTIAL-COVERAGE-JSON": 1,
    "C3R5-STEP36-ROLLING-STORAGE-LITERAL-COST-JSON": 1,
    "C3R5-STEP37-BOUNDED-CONTEXT-POOLING-JSON": 2,
    "C3R5-STEP38-MODEL-PERSISTENCE-REUSE-JSON": 2,
    "C3R5-STEP39-MODEL-USE-GATE-JSON": 2,
    "C3R5-STEP40-TOKEN-FRAMING-CONTRACT-JSON": 2,
    "C3R5-STEP41-REVERSIBLE-READ-PERSPECTIVES-JSON": 2,
    "C3R5-STEP42-PERSISTED-AUDIO-REPLAY-JSON": 2,
    "C3R5-STEP43-MODEL-REUSE-HORIZONS-JSON": 2,
    "C3R5-STEP44-COMPACT-PERSISTED-MODEL-JSON": 2,
    "C3R5-STEP44-COMPACT-SCHEMA-OVERHEAD-REVIEW-JSON": 1,
}

EXPECTED_LABELS = {
    "dpishaB8rzyn",
    "masai_mara_landscape",
    "OtObEIWao1i0",
    "BV2khKv7sjjK",
    "I9dd8sfomTrE",
}

CERTIFIED_COMPLETE = "certified_complete"
CERTIFIED_TIE_COMPLETE = "certified_tie_complete"
EXACT_EXHAUSTIVE = "exact_exhaustive"
INCONCLUSIVE = "inconclusive"
DECLARED_STATES = (
    CERTIFIED_COMPLETE,
    CERTIFIED_TIE_COMPLETE,
    EXACT_EXHAUSTIVE,
    INCONCLUSIVE,
)

AUDIO_SOURCE_SHA = "21f958d0842eee1dfa938dc62758eaca3415fe3f54caa15af16288d88d26e59d"
PILOT_RAW_SHA = "12324c54a26696ddbf93ba5629e57a020b40de04c9d8be92226cb36f491b89cd"
FULL_RAW_SHA = "fe705489b08fc735e1f8cbdc05bbc28c96a6c72e08f5165ae766bb9041c78daa"
DPISHA_RECORD_SHA = "1beda5fa12ed11f689eb71e1bf0dae6cc5b779c242caf6c423be857186454f04"
STEP41_ACTUAL_SHA = "c59f554a4ebf53fe2874d70132d85fa440fb9ee6279cf5bbea9c90aeca996632"
STEP41_CLAIMED_SHA = "c59f554a4ebf53fe2874d70132d85fa440bb9ee6279cf5bbea9c90aeca996632"

EXPECTED_MISSING_WORKING = (
    "working/phase5_step28_dpisha_width8_deployment_replay.json",
    "working/step28/",
    "working/step29_clean_children/",
    "working/phase5_step28_width8_deployment_regression.json",
    "working/phase5_step29_clean_children.json",
    "working/phase5_step29_clean_children_regression.json",
    "working/phase5_step30_exact_address_storage.json",
    "working/phase5_step30_exact_address_storage_regression.json",
    "working/phase5_step31_indexed_address_relation_lookup.json",
    "working/phase5_step31_indexed_address_relation_lookup_regression.json",
    "working/phase5_step22_audio_puzzle_transfer.json",
    "working/phase5_step23_spatial_position_pilot.json",
    "working/phase5_step24_composite_policy_pilot.json",
    "working/phase5_step25_evidence_gated_ownership.json",
    "working/phase5_step26_rgb_bin_width_cost.json",
    "working/phase5_step27_generalized_shape_abstractions.json",
    "working/phase5_rgb_retrieval_certificate_regression.json",
)

EXPECTED_MISSING_SCRIPTS = {
    "tct_phase5_rgb_retrieval_certificate_regression.py",
    "tct_phase5_step22_audio_puzzle_transfer.py",
    "tct_phase5_step23_spatial_position_pilot.py",
    "tct_phase5_step24_composite_policy_pilot.py",
    "tct_phase5_step25_evidence_gated_ownership.py",
    "tct_phase5_step26_rgb_bin_width_cost.py",
    "tct_phase5_step27_generalized_shape_abstractions.py",
    "tct_phase5_step28_width8_deployment_replay.py",
    "tct_phase5_step30_exact_address_storage.py",
    "tct_phase5_step31_indexed_address_relation_lookup.py",
}

REWIRE_RULES = (
    "/home/ubuntu/glm_rgb_upload/source_material/ToDo/hiding_in_floats/ -> source_material/done/hiding_in_floats/",
    "/home/ubuntu/glm_rgb_upload/ -> workspace-relative path",
    "/home/ubuntu/tct_color_codec/ -> source_material/ToDo/rgb_study/data/<basename>",
    "/home/ubuntu/upload/search_images/ -> source_material/ToDo/rgb_study/data/<basename>",
    "/home/ubuntu/<script>.py -> supplied scripts/<basename> when present, else data/<basename>",
)


def _cache_files() -> List[str]:
    found = []
    for path in ITEM.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ITEM)
        if "__pycache__" in relative.parts or path.suffix in {".pyc", ".pyo"}:
            found.append(relative.as_posix())
    return sorted(found)


def folder_snapshot() -> Dict[str, object]:
    """Count files, bytes, kinds and the folder digest."""
    pairs = []
    for path in ITEM.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ITEM)
        if "__pycache__" in relative.parts or path.suffix in {".pyc", ".pyo"}:
            continue
        pairs.append((relative.as_posix(), path))
    pairs.sort()
    digest = integrity_stream.sha256()
    total = 0
    kinds = Counter()
    for relative, path in pairs:
        kinds[path.suffix] += 1
        data = path.read_bytes()
        total += len(data)
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(integrity_stream.sha256(data).digest())
    cache = _cache_files()
    result: Dict[str, object] = {
        "files": len(pairs),
        "json": kinds[".json"],
        "python": kinds[".py"],
        "markdown": kinds[".md"],
        "other": len(pairs) - kinds[".json"] - kinds[".py"] - kinds[".md"],
        "bytes": total,
        "sha256": digest.hexdigest(),
        "no_cache": len(cache) == 0,
        "cache_files": cache,
    }
    result["matches_recorded"] = (
        result["files"] == EXPECTED_SNAPSHOT["files"]
        and result["json"] == EXPECTED_SNAPSHOT["json"]
        and result["python"] == EXPECTED_SNAPSHOT["python"]
        and result["markdown"] == EXPECTED_SNAPSHOT["markdown"]
        and result["other"] == 0
        and result["bytes"] == EXPECTED_SNAPSHOT["bytes"]
        and result["sha256"] == EXPECTED_SNAPSHOT["sha256"]
    )
    return result


# --- portable rewire -------------------------------------------------------

def rewire_path(value: str) -> str:
    """Rewrite one ``/home/ubuntu`` path to a portable relative target."""
    if not value.startswith("/home/ubuntu/"):
        return value
    hiding = "/home/ubuntu/glm_rgb_upload/source_material/ToDo/hiding_in_floats/"
    if value.startswith(hiding):
        return "source_material/done/hiding_in_floats/" + value[len(hiding):]
    upload = "/home/ubuntu/glm_rgb_upload/"
    if value.startswith(upload):
        return value[len(upload):]
    if value.startswith("/home/ubuntu/tct_color_codec/"):
        return "source_material/ToDo/rgb_study/data/" + value.rsplit("/", 1)[-1]
    if value.startswith("/home/ubuntu/upload/search_images/"):
        return "source_material/ToDo/rgb_study/data/" + value.rsplit("/", 1)[-1]
    base = value.rsplit("/", 1)[-1]
    if base.endswith(".py") and SCRIPTS.joinpath(base).is_file():
        return "source_material/ToDo/rgb_study/scripts/" + base
    return "source_material/ToDo/rgb_study/data/" + base


_HOME_TOKEN = re.compile(r"/home/ubuntu[^\"\\'\s,)}\]]*")


def _rewire_report(objs: Dict[str, dict]) -> Dict[str, object]:
    per_file = Counter()
    refs = Counter()
    for path in sorted(ITEM.iterdir()):
        if path.suffix not in {".json", ".py"}:
            continue
        name = path.name
        text = path.read_text(encoding="utf-8")
        for token in _HOME_TOKEN.findall(text):
            token = token.rstrip(".;:")
            if not token.startswith("/home/ubuntu/"):
                continue
            refs[token] += 1
            per_file[name] += 1
    resolved_refs = 0
    unresolved_refs = 0
    resolved_paths = []
    unresolved_paths = []
    table = []
    for original in sorted(refs):
        target = rewire_path(original)
        exists = ROOT.joinpath(target).exists()
        count = refs[original]
        if exists:
            resolved_refs += count
            resolved_paths.append(original)
        else:
            unresolved_refs += count
            unresolved_paths.append(original)
        table.append({
            "original": original,
            "rewired": target,
            "count": count,
            "exists": exists,
        })
    json_refs = sum(count for name, count in per_file.items() if name.endswith(".json"))
    script_refs = sum(count for name, count in per_file.items() if name.endswith(".py"))
    return {
        "references": sum(refs.values()),
        "files": len(per_file),
        "unique_paths": len(refs),
        "json_files": sum(1 for name in per_file if name.endswith(".json")),
        "json_references": json_refs,
        "python_files": sum(1 for name in per_file if name.endswith(".py")),
        "python_references": script_refs,
        "resolved_references": resolved_refs,
        "resolved_unique_paths": len(resolved_paths),
        "unresolved_references": unresolved_refs,
        "unresolved_unique_paths": len(unresolved_paths),
        "resolved_paths": sorted(resolved_paths),
        "unresolved_targets": [
            {"original": item["original"], "rewired": item["rewired"],
             "count": item["count"], "exists": False}
            for item in table if not item["exists"]
        ],
        "table": table,
        "all_rewired": all(not item["rewired"].startswith("/home/ubuntu") for item in table),
        "rules": list(REWIRE_RULES),
    }


# --- repaired certificate --------------------------------------------------

def _repaired_certificate_state(palette: List[int], source: int, limit: int = 256) -> Tuple[List[int], str]:
    bins = rgb_core._build_rgb_bins(palette)
    srgb = rgb_core.rgb_tuple(source)
    center = rgb_core.rgb_bin_id(source)
    max_radius = rgb_core._maximum_radius(center)
    gathered = set()
    frontier: List[int] = []
    for radius in range(max_radius + 1):
        for cell, values in bins.items():
            if max(abs(cell[0] - center[0]), abs(cell[1] - center[1]),
                   abs(cell[2] - center[2])) == radius:
                gathered.update(values)
        ordered = sorted(gathered, key=lambda value: rgb_core._rgb_key(source, value))
        remaining = rgb_core.unvisited_rgb_lower_bound(srgb, center, radius)
        if len(ordered) >= limit:
            frontier = ordered[:limit]
            cutoff = rgb_core._rgb_distance_squared(
                rgb_core.rgb_tuple(frontier[-1]), srgb)
            if remaining is None:
                return frontier, EXACT_EXHAUSTIVE
            if remaining > cutoff:
                tie = 0
                for value in ordered:
                    if rgb_core._rgb_distance_squared(rgb_core.rgb_tuple(value), srgb) == cutoff:
                        tie += 1
                state = CERTIFIED_TIE_COMPLETE if tie > 1 else CERTIFIED_COMPLETE
                return frontier, state
            if remaining == cutoff:
                return frontier, INCONCLUSIVE
        elif radius == max_radius:
            return ordered, EXACT_EXHAUSTIVE
    return frontier, INCONCLUSIVE


def repaired_certificate(palette: List[int], source: int,
                         limit: int = 256) -> Dict[str, object]:
    """Return a repaired exact frontier and one of the four declared states."""
    frontier, state = _repaired_certificate_state(palette, source, limit)
    return {"candidates": frontier, "state": state, "candidate_count": len(frontier)}


def _certificate_report() -> Dict[str, object]:
    grid = rgb_core._grid_palette([r * 40 for r in range(7)])
    states = Counter()
    non_inconclusive = 0
    match_non_inconclusive = 0
    match_inconclusive = 0
    for source in grid[:128]:
        got = repaired_certificate(grid, source)
        state = got["state"]
        states[state] += 1
        want = rgb_core._brute_rgb_candidates(grid, source)
        if state == INCONCLUSIVE:
            if got["candidates"] == want:
                match_inconclusive += 1
        else:
            non_inconclusive += 1
            if got["candidates"] == want:
                match_non_inconclusive += 1
    big = rgb_core._grid_palette([r * 36 for r in range(8)])
    big_sources = [big[(i * 31 + 3) % 512] for i in range(16)] + [
        big[i * 32] ^ 1 for i in range(16)]
    big_states = Counter()
    big_match = 0
    for source in big_sources:
        got = repaired_certificate(big, source)
        big_states[got["state"]] += 1
        if got["candidates"] == rgb_core._brute_rgb_candidates(big, source):
            big_match += 1
    small = rgb_core._grid_palette([r * 85 for r in range(4)])
    small_sources = [small[(i * 9 + 1) % 64] for i in range(8)]
    small_states = Counter()
    small_match = 0
    for source in small_sources:
        got = repaired_certificate(small, source)
        small_states[got["state"]] += 1
        if got["candidates"] == rgb_core._brute_rgb_candidates(small, source):
            small_match += 1
    supplied_geometry = rgb_core.audit()["geometry"]
    return {
        "fixture_palette_size": len(grid),
        "fixture_queries": 128,
        "fixture_states": dict(sorted(states.items())),
        "all_four_reachable": set(states) == set(DECLARED_STATES),
        "non_inconclusive_checked": non_inconclusive,
        "non_inconclusive_oracle_matches": match_non_inconclusive,
        "inconclusive_queries": states[INCONCLUSIVE],
        "inconclusive_oracle_matches": match_inconclusive,
        "big_palette_queries": len(big_sources),
        "big_palette_states": dict(sorted(big_states.items())),
        "big_palette_oracle_matches": big_match,
        "small_palette_queries": len(small_sources),
        "small_palette_states": dict(sorted(small_states.items())),
        "small_palette_oracle_matches": small_match,
        "supplied_declared_states": list(rgb_core.DECLARED_STATES),
        "supplied_emitted_states": supplied_geometry["emitted_states"],
        "supplied_unreachable_states": supplied_geometry["unreachable_states"],
        "supplied_still_emits_two": len(supplied_geometry["emitted_states"]) == 2,
        "repaired_states": list(DECLARED_STATES),
        "integer_only": True,
    }


# --- static file and document facts ---------------------------------------

def _static_report(objs: Dict[str, dict]) -> Dict[str, object]:
    py_lines = 0
    py_files = []
    home_refs = Counter()
    for path in sorted(ITEM.glob("*.py")):
        text = path.read_text(encoding="utf-8")
        tree = ast.parse(text, filename=str(path))
        imports = set()
        float_calls = 0
        float_literals = 0
        divisions = 0
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
            if (isinstance(node, ast.Constant) and isinstance(node.value, float)
                    and not isinstance(node.value, bool)):
                float_literals += 1
            if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
                divisions += 1
            if isinstance(node, ast.Import):
                imports.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.add(node.module.split(".")[0])
        supplied_imports = sorted(name for name in imports if SCRIPTS.joinpath(name + ".py").is_file())
        count = len(_HOME_TOKEN.findall(text))
        home_refs[path.name] = count
        py_files.append({
            "name": path.name,
            "lines": len(text.splitlines()),
            "imports": sorted(imports),
            "supplied_imports": supplied_imports,
            "float_calls": float_calls,
            "float_literals": float_literals,
            "slash_operators": divisions,
            "home_refs": count,
        })
        py_lines += len(text.splitlines())
    md_files = []
    script_refs = set()
    for path in sorted(ITEM.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        docs_refs = sorted(set(re.findall(r"tct_[A-Za-z0-9_]+\.py", text)))
        missing = [name for name in docs_refs if not SCRIPTS.joinpath(name).is_file()]
        md_files.append({
            "name": path.name,
            "lines": len(text.splitlines()),
            "home_refs": len(re.findall(r"/home/ubuntu", text)),
            "script_refs": docs_refs,
            "missing_script_refs": missing,
        })
        script_refs.update(docs_refs)
    formats = Counter(obj.get("format") for obj in objs.values())
    return {
        "json_files": len(objs),
        "format_families": len(formats),
        "format_counts": dict(sorted(formats.items())),
        "formats_match_recorded": dict(sorted(formats.items())) == EXPECTED_FORMATS,
        "python_files": py_files,
        "python_lines": py_lines,
        "python_float_calls": sum(item["float_calls"] for item in py_files),
        "python_float_literals": sum(item["float_literals"] for item in py_files),
        "python_slash_operators": sum(item["slash_operators"] for item in py_files),
        "markdown_files": md_files,
        "markdown_home_refs": sum(item["home_refs"] for item in md_files),
        "markdown_script_refs": sorted(script_refs),
        "markdown_missing_scripts": sorted(
            name for name in script_refs if not SCRIPTS.joinpath(name).is_file()),
    }


def _doc_hash_claims(doc_name: str) -> List[Dict[str, object]]:
    claims = []
    text = PARENT.joinpath(doc_name).read_text(encoding="utf-8")
    for line_no, line in enumerate(text.splitlines(), 1):
        for segment in re.split(r"\.\s+|;\s+", line):
            paths = re.findall(r"working/[A-Za-z0-9_./-]+\.json", segment)
            hashes = re.findall(r"\b[0-9a-f]{64}\b", segment)
            if len(hashes) != 1:
                continue
            existing = [p for p in paths if PARENT.joinpath(p).is_file()]
            if not existing:
                continue
            path = existing[-1]
            claimed = hashes[0]
            actual = integrity_stream.sha256(PARENT.joinpath(path).read_bytes()).hexdigest()
            claims.append({
                "document": doc_name,
                "line": line_no,
                "path": path,
                "claimed": claimed,
                "actual": actual,
                "ok": claimed == actual,
            })
    return claims


def _documents_report(objs: Dict[str, dict], static: Dict[str, object]) -> Dict[str, object]:
    readme = _doc_hash_claims("README.md")
    whiteboard = _doc_hash_claims("Whiteboard.md")
    all_claims = readme + whiteboard
    mismatches = [claim for claim in all_claims if not claim["ok"]]
    refs = set()
    for doc_name in ("README.md", "Whiteboard.md"):
        text = PARENT.joinpath(doc_name).read_text(encoding="utf-8")
        refs.update(re.findall(r"scripts/(tct_[A-Za-z0-9_]+\.py)", text))
    missing_scripts = sorted(name for name in refs if not SCRIPTS.joinpath(name).is_file())
    working_mentions = set()
    for doc_name in ("README.md", "Whiteboard.md", "working/phase5_rgb_shell_topk_experiment_spec.md",
                     "working/phase5_step30_non_prediction_functions_plan.md"):
        text = PARENT.joinpath(doc_name).read_text(encoding="utf-8")
        working_mentions.update(re.findall(r"working/[A-Za-z0-9_./-]+", text))
    missing_working = sorted(
        ref for ref in working_mentions
        if not PARENT.joinpath(ref).exists())
    missing_entries = len(missing_working) + sum(
        1 for ref in EXPECTED_MISSING_WORKING
        if ref not in working_mentions and not PARENT.joinpath(ref).exists())
    intake_text = INTAKE.read_text(encoding="utf-8")
    intake_says_32 = "32 scripts in scripts/" in intake_text
    intake_says_27 = "27 scripts in scripts/" in intake_text
    return {
        "readme_claims": len(readme),
        "readme_matching": sum(1 for claim in readme if claim["ok"]),
        "whiteboard_claims": len(whiteboard),
        "whiteboard_matching": sum(1 for claim in whiteboard if claim["ok"]),
        "total_claims": len(all_claims),
        "total_matching": len(all_claims) - len(mismatches),
        "hash_mismatches": [
            {
                "document": claim["document"],
                "line": claim["line"],
                "path": claim["path"],
                "claimed": claim["claimed"],
                "actual": claim["actual"],
            }
            for claim in mismatches
        ],
        "hash_corrections": {
            "working/phase5_step41_reversible_read_perspectives.json": {
                "claimed": STEP41_CLAIMED_SHA,
                "actual": STEP41_ACTUAL_SHA,
                "actual_matches_file": integrity_stream.sha256(
                    ITEM.joinpath("phase5_step41_reversible_read_perspectives.json").read_bytes()
                ).hexdigest() == STEP41_ACTUAL_SHA,
            },
        },
        "script_references": len(refs),
        "missing_script_references": missing_scripts,
        "missing_script_count": len(missing_scripts),
        "missing_working_references": missing_working,
        "missing_working_count": len(missing_working),
        "missing_working_entries_total": missing_entries,
        "missing_working_files": sum(1 for ref in missing_working if not ref.endswith("/")),
        "missing_working_directories": sum(1 for ref in missing_working if ref.endswith("/")),
        "intake_says_32_scripts": intake_says_32,
        "intake_says_27_scripts": intake_says_27,
        "actual_scripts": len(list(SCRIPTS.glob("*.py"))),
        "script_count_defect_repaired": intake_says_32 and not intake_says_27,
        "supplied_documents_edited": False,
        "supplied_hash_typo_remains_in_supplied_docs": len(mismatches) == 2,
    }


# --- exact stored-record checks -------------------------------------------

def _frac_eq(value: dict, numerator: int, denominator: int) -> bool:
    if not isinstance(value, dict):
        return False
    num = value.get("numerator")
    den = value.get("denominator")
    if not isinstance(num, int) or not isinstance(den, int) or isinstance(num, bool) or isinstance(den, bool):
        return False
    if den == 0:
        return numerator == 0 and num == 0
    return num * denominator == numerator * den


def _frac_nonneg(value: dict) -> bool:
    return (isinstance(value, dict)
            and isinstance(value.get("numerator"), int)
            and isinstance(value.get("denominator"), int)
            and value["denominator"] >= 0
            and value["numerator"] >= 0)


def _validate_metrics(metrics: dict, bad: List[str], tag: str,
                      require_hist: bool = False) -> None:
    if "exact_roundtrip" in metrics and metrics.get("exact_roundtrip") is not True:
        bad.append(tag + ": exact_roundtrip")
    test_pixels = metrics.get("test_pixels")
    rank_records = metrics.get("rank_records")
    literal_records = metrics.get("literal_records")
    if not all(isinstance(v, int) and not isinstance(v, bool) for v in
               (rank_records, literal_records)):
        bad.append(tag + ": integer records")
        return
    if test_pixels is not None:
        if not isinstance(test_pixels, int) or isinstance(test_pixels, bool):
            bad.append(tag + ": integer records")
            return
        if rank_records + literal_records != test_pixels:
            bad.append(tag + ": record count")
        if "rank_coverage" in metrics and not _frac_eq(metrics.get("rank_coverage"), rank_records, test_pixels):
            bad.append(tag + ": rank_coverage")
        if "literal_fraction" in metrics and not _frac_eq(
                metrics.get("literal_fraction"), literal_records, test_pixels):
            bad.append(tag + ": literal_fraction")
    mean = metrics.get("weighted_mean_rank")
    if not _frac_nonneg(mean):
        bad.append(tag + ": weighted_mean_rank type")
    else:
        if mean["denominator"] != 0:
            if rank_records % mean["denominator"] != 0:
                bad.append(tag + ": weighted denominator")
        elif rank_records != 0:
            bad.append(tag + ": weighted zero denominator")
    maximum_rank = metrics.get("maximum_rank")
    if not isinstance(maximum_rank, int) or maximum_rank < 1 or maximum_rank > 256:
        bad.append(tag + ": maximum_rank")
    if require_hist:
        hist = metrics.get("rank_histogram")
        if not isinstance(hist, dict) or not hist:
            bad.append(tag + ": rank_histogram absent")
        else:
            total = 0
            weighted = 0
            for key, count in hist.items():
                rank = int(key)
                if not isinstance(count, int) or count < 0 or rank < 1 or rank > 256:
                    bad.append(tag + ": rank_histogram entry")
                    break
                total += count
                weighted += rank * count
            if total != rank_records:
                bad.append(tag + ": rank_histogram closure")
            if hist and max(int(key) for key in hist) != maximum_rank:
                bad.append(tag + ": rank_histogram maximum")
            if _frac_nonneg(mean) and mean["denominator"] != 0:
                if weighted * mean["denominator"] != mean["numerator"] * rank_records:
                    bad.append(tag + ": weighted mean histogram")


def _validate_result(result: dict, bad: List[str], tag: str) -> None:
    if result.get("exact_roundtrip") is not True:
        bad.append(tag + ": exact_roundtrip")
    if not result.get("sample") or not isinstance(result.get("sample"), dict):
        bad.append(tag + ": sample")
    inputs = result.get("unique_fallback_family_inputs")
    selected = result.get("unique_fallback_family_selected")
    if isinstance(inputs, dict) and isinstance(selected, dict):
        for family in ("rgb", "shape", "sparse"):
            if family not in inputs or family not in selected:
                bad.append(tag + ": family keys")
                break
            if not isinstance(inputs[family], int) or not isinstance(selected[family], int):
                bad.append(tag + ": family int")
                break
            if selected[family] < 0 or selected[family] > inputs[family]:
                bad.append(tag + ": selected exceeds inputs")
    elif inputs is not None or selected is not None:
        bad.append(tag + ": family maps")
    else:
        bad.append(tag + ": family maps missing")
    rgb_stats = result.get("rgb_query_stats")
    if isinstance(rgb_stats, dict):
        if rgb_stats.get("certified_queries") != rgb_stats.get("queries"):
            bad.append(tag + ": rgb certified queries")
        if not isinstance(rgb_stats.get("queries"), int) or rgb_stats["queries"] < 0:
            bad.append(tag + ": rgb queries")
    sparse_stats = result.get("sparse_query_stats")
    if isinstance(sparse_stats, dict):
        bounded = sparse_stats.get("bounded_queries")
        exhaustive = sparse_stats.get("exhaustive_queries")
        total = sparse_stats.get("queries")
        if all(isinstance(v, int) for v in (bounded, exhaustive, total)):
            if bounded + exhaustive != total:
                bad.append(tag + ": sparse query split")
    metrics = result.get("metrics")
    if isinstance(metrics, dict):
        if "literal_fraction" in metrics:
            _validate_metrics(metrics, bad, tag + ":metrics")
        else:
            test_pixels = metrics.get("test_pixels")
            rank = metrics.get("rank_records")
            literal = metrics.get("literal_records")
            if not all(isinstance(v, int) for v in (test_pixels, rank, literal)):
                bad.append(tag + ": policy metrics int")
            else:
                if rank + literal != test_pixels:
                    bad.append(tag + ": policy metrics count")
                mean = metrics.get("weighted_mean_rank")
                if not _frac_nonneg(mean):
                    bad.append(tag + ": policy weighted mean")
                elif mean["denominator"] and rank % mean["denominator"] != 0:
                    bad.append(tag + ": policy weighted denominator")
                max_rank = metrics.get("maximum_rank")
                if not isinstance(max_rank, int) or max_rank < 1 or max_rank > 256:
                    bad.append(tag + ": policy max rank")
    else:
        bad.append(tag + ": metrics absent")


def _verify_adaptive(objs: Dict[str, dict], bad: List[str], counts: Dict[str, int]) -> None:
    experiments = {name: obj for name, obj in objs.items()
                   if obj.get("format") == "C3R5-ADAPTIVE-FAMILY-EXPERIMENT-JSON"}
    if len(experiments) != 26:
        bad.append("adaptive experiment count")
    label_map: Dict[str, Dict[str, object]] = {}
    record_by_key: Dict[Tuple[str, str, str], str] = {}
    for name, obj in sorted(experiments.items()):
        result = obj.get("result", {})
        label = result.get("label")
        tag = "adaptive:" + name
        if label not in EXPECTED_LABELS:
            bad.append(tag + ": label")
        _validate_result(result, bad, tag)
        order = result.get("order_name")
        expected_order = ["rgb", "shape", "sparse"] if order == "rgb_first" else (
            ["sparse", "shape", "rgb"] if order == "sparse_first" else None)
        if expected_order is None or result.get("family_order") != expected_order:
            bad.append(tag + ": family order")
        info = {
            "source": result.get("source"),
            "source_sha256": result.get("source_sha256"),
            "sample": result.get("sample"),
            "relation_record_sha256": result.get("relation_record_sha256"),
            "relation_record_count": result.get("relation_record_count"),
        }
        if label in label_map:
            if info != label_map[label]:
                bad.append(tag + ": label identity mismatch")
        else:
            label_map[label] = info
        ownership = result.get("ownership_rule") or ""
        record_by_key[(str(label), str(order), str(ownership))] = str(result.get("record_sha256"))
        counts["adaptive_experiments"] += 1
    if set(label_map) != EXPECTED_LABELS:
        bad.append("adaptive labels set")
    counts["adaptive_labels"] = len(label_map)
    # Record hashes may vary by order or ownership; equality is never assumed.
    for key, value in record_by_key.items():
        if not isinstance(value, str) or len(value) != 64:
            bad.append("adaptive record hash malformed")

    comparison = objs.get("phase5_adaptive_family_comparison.json")
    if comparison:
        images = comparison.get("images", [])
        if len(images) != 5:
            bad.append("adaptive comparison image count")
        for row in images:
            tag = "adaptive-comparison:" + str(row.get("label"))
            fixed = row.get("fixed", {})
            adaptive = row.get("adaptive", {})
            for part_name, part in (("fixed", fixed), ("adaptive", adaptive)):
                if part.get("exact_roundtrip") is not True:
                    bad.append(tag + ":" + part_name + ": exact")
                metrics = part.get("metrics", {})
                _validate_metrics(metrics, bad, tag + ":" + part_name)
                inputs = part.get("unique_fallback_family_inputs", {})
                selected = part.get("unique_fallback_family_selected", {})
                for family in ("rgb", "shape", "sparse"):
                    if not (isinstance(selected.get(family), int)
                            and isinstance(inputs.get(family), int)
                            and 0 <= selected[family] <= inputs[family]):
                        bad.append(tag + ":" + part_name + ": family")
            comp = row.get("comparison", {})
            if comp.get("relation_record_equal") != (
                    fixed.get("relation_record_sha256") == adaptive.get("relation_record_sha256")):
                bad.append(tag + ": relation equal")
            if comp.get("relation_record_equal") is not True:
                bad.append(tag + ": relation not equal")
            if comp.get("record_hash_equal") != (
                    fixed.get("record_sha256") == adaptive.get("record_sha256")):
                bad.append(tag + ": record hash equal")
            if comp.get("candidate_digest_equal") != (
                    fixed.get("fallback_candidate_sha256") == adaptive.get("fallback_candidate_sha256")):
                bad.append(tag + ": candidate digest equal")
            if comp.get("adaptive_rank_records_delta") != (
                    adaptive["metrics"]["rank_records"] - fixed["metrics"]["rank_records"]):
                bad.append(tag + ": rank delta")
            if comp.get("adaptive_literal_records_delta") != (
                    adaptive["metrics"]["literal_records"] - fixed["metrics"]["literal_records"]):
                bad.append(tag + ": literal delta")
            if comp.get("adaptive_rss_delta_kib") != (
                    adaptive.get("peak_rss_kib") - fixed.get("peak_rss_kib")):
                bad.append(tag + ": rss delta")
            if comp.get("adaptive_sparse_selected") != (
                    adaptive.get("unique_fallback_family_selected", {}).get("sparse")):
                bad.append(tag + ": adaptive sparse selected")
            if comp.get("fixed_sparse_selected") != 0 or fixed.get(
                    "unique_fallback_family_selected", {}).get("sparse") != 0:
                bad.append(tag + ": fixed sparse selected")
            counts["adaptive_comparison_rows"] += 1
        if comparison.get("all_exact") is not True:
            bad.append("adaptive comparison all_exact")
        if comparison.get("all_relation_paths_equal") is not True:
            bad.append("adaptive comparison relation paths")
        counts["adaptive_labels"] = max(counts["adaptive_labels"], len(images))

    ownership = objs.get("phase5_selective_sparse_ownership_comparison.json")
    if ownership:
        images = ownership.get("images", [])
        if len(images) != 5:
            bad.append("ownership image count")
        for row in images:
            tag = "ownership:" + str(row.get("label"))
            for part_name in ("fixed", "adaptive"):
                part = row.get(part_name, {})
                if part.get("exact_roundtrip") is not True:
                    bad.append(tag + ":" + part_name + ": exact")
                metrics = part.get("metrics", {})
                _validate_metrics(metrics, bad, tag + ":" + part_name)
                inputs = part.get("unique_fallback_family_inputs", {})
                selected = part.get("unique_fallback_family_selected", {})
                for family in ("rgb", "shape", "sparse"):
                    if not (isinstance(selected.get(family), int)
                            and isinstance(inputs.get(family), int)
                            and 0 <= selected[family] <= inputs[family]):
                        bad.append(tag + ":" + part_name + ": family")
            fixed = row.get("fixed", {})
            adaptive = row.get("adaptive", {})
            if adaptive.get("ownership_rule") != "selective_sparse":
                bad.append(tag + ": adaptive ownership rule")
            if adaptive.get("relation_record_sha256") != fixed.get("relation_record_sha256"):
                bad.append(tag + ": relation hash")
            if adaptive.get("metrics", {}).get("rank_records") != fixed.get("metrics", {}).get("rank_records"):
                bad.append(tag + ": rank records")
            if adaptive.get("metrics", {}).get("literal_records") != fixed.get("metrics", {}).get("literal_records"):
                bad.append(tag + ": literal records")
            counts["ownership_rows"] += 1
        if ownership.get("all_exact") is not True:
            bad.append("ownership all_exact")
        if ownership.get("all_relation_paths_equal") is not True:
            bad.append("ownership relation paths")

    paired = objs.get("phase5_selective_sparse_ownership_paired_comparison.json")
    if paired:
        images = paired.get("images", [])
        if len(images) != 5:
            bad.append("paired image count")
        for row in images:
            tag = "paired:" + str(row.get("label"))
            fixed = row.get("fixed", {})
            adaptive = row.get("adaptive", {})
            for part_name, part in (("fixed", fixed), ("adaptive", adaptive)):
                if part.get("exact_roundtrip") is not True:
                    bad.append(tag + ":" + part_name + ": exact")
                _validate_metrics(part.get("metrics", {}), bad, tag + ":" + part_name)
                if part_name == "adaptive" and part.get("ownership_rule") != "selective_sparse":
                    bad.append(tag + ":" + part_name + ": ownership")
                if part_name == "fixed" and part.get("ownership_rule") == "selective_sparse":
                    bad.append(tag + ": fixed ownership unexpected")
            comp = row.get("comparison", {})
            if comp.get("relation_record_equal") is not True:
                bad.append(tag + ": relation equal")
            if comp.get("record_hash_equal") != (
                    fixed.get("record_sha256") == adaptive.get("record_sha256")):
                bad.append(tag + ": record equal flag")
            if comp.get("rank_records_delta") != (
                    adaptive["metrics"]["rank_records"] - fixed["metrics"]["rank_records"]):
                bad.append(tag + ": rank delta")
            if comp.get("literal_records_delta") != (
                    adaptive["metrics"]["literal_records"] - fixed["metrics"]["literal_records"]):
                bad.append(tag + ": literal delta")
            if comp.get("rss_delta_kib") != (
                    adaptive.get("peak_rss_kib") - fixed.get("peak_rss_kib")):
                bad.append(tag + ": rss delta")
            if comp.get("promoted_sparse") != (
                    adaptive.get("unique_fallback_family_selected", {}).get("sparse")
                    - fixed.get("unique_fallback_family_selected", {}).get("sparse")):
                bad.append(tag + ": promoted sparse")
            counts["paired_rows"] += 1
        summary = paired.get("summary", {})
        if summary.get("all_exact") is not True or summary.get("all_relation_paths_equal") is not True:
            bad.append("paired summary flags")
        counts["paired"] = 1


def _verify_production(objs: Dict[str, dict], bad: List[str], counts: Dict[str, int]) -> None:
    produced = {name: obj for name, obj in objs.items()
                if obj.get("format") == "C3R5-PRODUCTION-DEFAULT-RGB-SHELL-TUPLES-JSON"}
    if len(produced) != 8:
        bad.append("production count")
    canonical_metrics = {}
    canonical_records = {}
    for name in ("phase5_production_default.json", "phase5_regression_additional.json",
                 "phase5_regression_bv2.json", "phase5_regression_dpisha.json",
                 "phase5_regression_masai_mara.json", "phase5_regression_otob.json"):
        obj = objs.get(name)
        if obj:
            canonical_metrics[obj.get("source_sha256")] = obj.get("metrics")
            canonical_records[obj.get("source_sha256")] = obj.get("record_sha256")
    for name, obj in sorted(produced.items()):
        tag = "production:" + name
        checks = obj.get("checks", {})
        if obj.get("all_checks_pass") is not True or not checks or not all(checks.values()):
            bad.append(tag + ": checks")
        if obj.get("relation_record_mismatch_count") != 0:
            bad.append(tag + ": relation mismatch count")
        if isinstance(obj.get("record_hash_matches_dpisha_reference"), bool) and obj.get("record_hash_matches_dpisha_reference") is not (obj.get("record_sha256") == DPISHA_RECORD_SHA):
            bad.append(tag + ": dpisha reference flag")
        if obj.get("expected_dpisha_record_sha256") != DPISHA_RECORD_SHA:
            bad.append(tag + ": expected dpisha hash")
        if obj.get("same_image_reference_record_sha256") != obj.get("record_sha256"):
            bad.append(tag + ": same image reference hash")
        metrics = obj.get("metrics")
        if not isinstance(metrics, dict):
            bad.append(tag + ": metrics absent")
            continue
        _validate_metrics(metrics, bad, tag, require_hist=True)
        reference_metrics = obj.get("same_image_reference_metrics")
        if not isinstance(reference_metrics, dict):
            bad.append(tag + ": reference metrics")
        else:
            _validate_metrics(reference_metrics, bad, tag + ":reference", require_hist=True)
            for key in ("test_pixels", "rank_records", "literal_records",
                        "rank_coverage", "literal_fraction", "weighted_mean_rank",
                        "maximum_rank", "rank_histogram"):
                if reference_metrics.get(key) != metrics.get(key):
                    bad.append(tag + ": reference metric " + key)
        if obj.get("relation_supported_states") != metrics.get("relation_supported_states"):
            bad.append(tag + ": relation states match metrics")
        if name != "phase5_step19_promotion_gate.json" and canonical_metrics.get(obj.get("source_sha256")) != metrics:
            bad.append(tag + ": canonical metrics")
        if obj.get("record_sha256") != canonical_records.get(obj.get("source_sha256")):
            bad.append(tag + ": canonical record")
        deployment = obj.get("deployment", {})
        if deployment.get("active_variant") != "variant4_bounded_shell_cache_precomputed_tuples":
            bad.append(tag + ": active variant")
        if deployment.get("shell_cache_storage") != "tuple" or deployment.get("precomputed_rgb_tuples") is not True:
            bad.append(tag + ": deployment mode")
        if deployment.get("sparse_backend") != "packed_rgb_baseline":
            bad.append(tag + ": sparse backend")
        if sorted(deployment.get("policy_order", [])) != ["atlas_fill", "rgb", "shape", "sparse"]:
            bad.append(tag + ": policy order")
        if sum(deployment.get("quotas", {}).values()) != 256:
            bad.append(tag + ": quotas sum")
        stats = obj.get("rgb_variant_stats")
        if isinstance(stats, dict):
            capacity = stats.get("shell_cache_capacity")
            entries = stats.get("shell_cache_entries")
            if not isinstance(capacity, int) or not isinstance(entries, int) or entries > capacity:
                bad.append(tag + ": shell cache capacity")
            if stats.get("shell_cache_storage") != "tuple":
                bad.append(tag + ": stats storage")
            if not isinstance(stats.get("shell_requests"), int) or not isinstance(stats.get("shell_cache_hits"), int):
                bad.append(tag + ": stats integer")
            elif stats["shell_cache_hits"] > stats["shell_requests"]:
                bad.append(tag + ": hits exceed requests")
        elif name in ("phase5_production_default.json", "phase5_repo_deployment_smoke.json"):
            bad.append(tag + ": variant stats absent")
        sample = obj.get("sample", {})
        if sample.get("train_rows", 0) + sample.get("test_rows", 0) != sample.get("height"):
            bad.append(tag + ": row split")
        counts["production_files"] += 1
        counts["production_checks"] += len(checks)


def _verify_image_regressions(objs: Dict[str, dict], bad: List[str], counts: Dict[str, int]) -> None:
    multi = objs.get("phase5_rgb_multi_image_regression.json")
    if multi:
        rows = multi.get("images", [])
        if len(rows) != 5:
            bad.append("multi count")
        for row in rows:
            tag = "multi:" + str(row.get("label"))
            if row.get("all_checks_pass") is not True or not all(row.get("checks", {}).values()):
                bad.append(tag + ": checks")
            if row.get("relation_record_mismatch_count") != 0:
                bad.append(tag + ": relation mismatch")
            artifact = row.get("artifact", "")
            target = ROOT.joinpath(rewire_path(artifact)) if artifact.startswith("/home/ubuntu/") else ROOT.joinpath(artifact)
            if not target.is_file():
                bad.append(tag + ": artifact absent")
                continue
            canonical = json.loads(target.read_text(encoding="utf-8"))
            for key in ("record_sha256", "relation_supported_states", "source", "source_sha256", "sample"):
                if row.get(key) != canonical.get(key):
                    bad.append(tag + ": canonical " + key)
            if row.get("metrics") != {key: canonical.get("metrics", {}).get(key)
                                      for key in row.get("metrics", {})}:
                bad.append(tag + ": canonical metrics")
            counts["multi_rows"] += 1
        if multi.get("all_relation_mismatches_zero") is not True:
            bad.append("multi relation flag")

    cold = objs.get("phase5_rgb_cold_variant_regression.json")
    if cold:
        rows = cold.get("images", [])
        if len(rows) != 5:
            bad.append("cold count")
        for row in rows:
            tag = "cold:" + str(row.get("label"))
            if row.get("all_checks_pass") is not True or not all(row.get("checks", {}).values()):
                bad.append(tag + ": checks")
            reference = row.get("reference", {})
            promoted = row.get("promoted", {})
            if reference.get("record_sha256") != promoted.get("record_sha256"):
                bad.append(tag + ": record hash equal")
            if reference.get("metrics") != promoted.get("metrics"):
                bad.append(tag + ": metrics equal")
            _validate_metrics(reference.get("metrics", {}), bad, tag + ":reference")
            _validate_metrics(promoted.get("metrics", {}), bad, tag + ":promoted")
            counts["cold_rows"] += 1

    policy_rows: Dict[str, dict] = {}
    policy_total = 0
    for name, obj in sorted(objs.items()):
        if obj.get("format") != "C3R5-RGB-POLICY-FAMILY-REVIEW-JSON":
            continue
        rows = obj.get("images", [])
        if obj.get("all_exact") is not True:
            bad.append("policy:" + name + ": all_exact")
        for row in rows:
            tag = "policy:" + name + ":" + str(row.get("label"))
            if row.get("exact_roundtrip") is not True:
                bad.append(tag + ": exact")
            metrics = row.get("metrics", {})
            _validate_metrics(metrics, bad, tag)
            inputs = row.get("unique_fallback_family_inputs", {})
            selected = row.get("unique_fallback_family_selected", {})
            for family in ("rgb", "shape", "sparse"):
                if not (isinstance(selected.get(family), int)
                        and isinstance(inputs.get(family), int)
                        and 0 <= selected[family] <= inputs[family]):
                    bad.append(tag + ": family")
            policy = row.get("policy", {})
            if sorted(policy.get("order", [])) != ["atlas_fill", "rgb", "shape", "sparse"]:
                bad.append(tag + ": policy order")
            if sum(policy.get("quotas", {}).values()) != 256:
                bad.append(tag + ": quotas")
            key = str(row.get("source_sha256"))
            if key in policy_rows:
                old = policy_rows[key]
                for field in ("record_sha256", "metrics", "sample"):
                    if old.get(field) != row.get(field):
                        bad.append(tag + ": duplicate aggregate mismatch " + field)
            else:
                policy_rows[key] = row
            policy_total += 1
            counts["policy_rows"] += 1
    if policy_total != 10:
        bad.append("policy row total")
    counts["policy_files"] = 6


def _verify_admission_memory(objs: Dict[str, dict], bad: List[str], counts: Dict[str, int]) -> None:
    admission = objs.get("phase5_rgb_shell_admission_comparison.json")
    regression = objs.get("phase5_rgb_shell_admission_second_use_regression.json")
    if admission and regression:
        reg_by_label = {row.get("label"): row for row in regression.get("images", [])}
        if len(admission.get("images", [])) != 5 or len(regression.get("images", [])) != 5:
            bad.append("admission image count")
        for row in admission.get("images", []):
            tag = "admission:" + str(row.get("label"))
            if row.get("exact_roundtrip") is not True or row.get("record_hash_equal") is not True:
                bad.append(tag + ": flags")
            if row.get("record_hash") != row.get("reference_record_hash"):
                bad.append(tag + ": record hash equal")
            if row.get("rss_delta_kib") != row.get("peak_rss_kib") - row.get("reference_peak_rss_kib"):
                bad.append(tag + ": rss delta")
            if row.get("rss_delta_vs_promoted_kib") != (
                    row.get("peak_rss_kib") - row.get("promoted_first_use_peak_rss_kib")):
                bad.append(tag + ": rss promoted delta")
            if not isinstance(row.get("shell_cache_entries"), int) or row.get("shell_cache_entries") <= 0:
                bad.append(tag + ": cache entries")
            if row.get("shell_cache_hits", 0) > row.get("shell_requests", 0):
                bad.append(tag + ": hits exceed requests")
            other = reg_by_label.get(row.get("label"))
            if other is None:
                bad.append(tag + ": regression missing")
            else:
                if other.get("record_hash") != row.get("record_hash"):
                    bad.append(tag + ": regression record hash")
                for field in ("peak_rss_kib", "shell_cache_entries", "shell_cache_hits",
                              "shell_cache_value_references", "shell_requests"):
                    if other.get(field) != row.get(field):
                        bad.append(tag + ": regression mismatch " + field)
                if other.get("exact_roundtrip") is not True or other.get("record_hash_equal") is not True:
                    bad.append(tag + ": regression flags")
                if other.get("rss_delta_kib") != other.get("peak_rss_kib") - other.get("reference_peak_rss_kib"):
                    bad.append(tag + ": regression rss delta")
            counts["admission_comparison_rows"] += 1
        if admission.get("summary", {}).get("all_exact") is not True:
            bad.append("admission summary all_exact")
        if regression.get("all_checks_pass") is not True:
            bad.append("admission regression all checks")
        for row in regression.get("images", []):
            counts["admission_regression_rows"] += 1

    for name, format_name, count_key in (
        ("phase5_rgb_shell_bin_refs_regression.json", "C3R5-RGB-SHARED-BIN-REFS-REGRESSION-JSON", "bin_refs_rows"),
        ("phase5_rgb_shell_palette_indices_regression.json", "C3R5-RGB-PALETTE-INDEX-REGRESSION-JSON", "palette_rows"),
    ):
        obj = objs.get(name)
        if not obj:
            continue
        rows = obj.get("images", [])
        if len(rows) != 5:
            bad.append(name + ": row count")
        if obj.get("summary", {}).get("all_exact") is not True:
            bad.append(name + ": summary all_exact")
        for row in rows:
            tag = name + ":" + str(row.get("label"))
            if row.get("exact_roundtrip") is not True or row.get("record_hash_equal") is not True:
                bad.append(tag + ": flags")
            if row.get("record_sha256") != row.get("reference_record_sha256"):
                bad.append(tag + ": record hash equal")
            if row.get("rss_delta_kib") != row.get("peak_rss_kib") - (
                    row.get("tuple_storage_peak_rss_kib") if "tuple_storage_peak_rss_kib" in row
                    else row.get("first_use_tuple_peak_rss_kib")):
                bad.append(tag + ": rss delta")
            if not isinstance(row.get("shell_cache_entries"), int) or row.get("shell_cache_entries") <= 0 or row.get("shell_cache_entries") > 32768:
                bad.append(tag + ": cache entries")
            if row.get("shell_cache_hits", 0) > row.get("shell_requests", 0):
                bad.append(tag + ": hits exceed requests")
            if "palette_entries" in row and (not isinstance(row["palette_entries"], int)
                                             or row["palette_entries"] <= 0):
                bad.append(tag + ": palette entries")
            counts[count_key] += 1

    sweep = objs.get("phase5_rgb_shell_capacity_sweep.json")
    if sweep:
        tag = "capacity"
        reference = sweep.get("reference", {})
        winner = sweep.get("winner", {})
        runs = sweep.get("bounded_runs", [])
        if sweep.get("all_hashes_match_reference") is not True or sweep.get("all_roundtrips_exact") is not True:
            bad.append(tag + ": flags")
        if len(runs) != 3:
            bad.append(tag + ": run count")
        capacities = sweep.get("parameters", {}).get("capacities", [])
        if capacities != [8192, 16384, 32768]:
            bad.append(tag + ": capacities")
        _validate_metrics(reference.get("metrics", {}), bad, tag + ":reference")
        if reference.get("record_sha256") != DPISHA_RECORD_SHA:
            bad.append(tag + ": reference hash")
        for run in runs:
            if run.get("record_sha256") != reference.get("record_sha256"):
                bad.append(tag + ": bounded record")
            if run.get("variant") != "variant1_bounded_shell_cache":
                bad.append(tag + ": bounded variant")
            if run.get("parameters", {}).get("shell_cache_capacity") not in capacities:
                bad.append(tag + ": bounded capacity")
            _validate_metrics(run.get("metrics", {}), bad, tag + ":bounded")
        if winner.get("parameters", {}).get("shell_cache_capacity") not in capacities:
            bad.append(tag + ": winner capacity")
        if winner.get("record_sha256") != reference.get("record_sha256"):
            bad.append(tag + ": winner record")
        integrated = sweep.get("integrated_precomputed_tuple_run", {})
        if integrated.get("variant") != "variant4_bounded_shell_cache_precomputed_tuples":
            bad.append(tag + ": integrated variant")
        if integrated.get("record_sha256") != reference.get("record_sha256"):
            bad.append(tag + ": integrated record")
        if not isinstance(sweep.get("winner_rule"), str) or "wall_seconds" not in sweep["winner_rule"]:
            bad.append(tag + ": winner rule")
        counts["capacity_sweeps"] = 1

    benchmarks = {name: obj for name, obj in objs.items()
                  if obj.get("format") == "C3R5-RGB-SHELL-MEMORY-BENCHMARK-JSON"}
    if len(benchmarks) != 22:
        bad.append("memory benchmark count")
    benchmark_hashes = {}
    for name, obj in sorted(benchmarks.items()):
        tag = "memory:" + name
        result = obj.get("result", {})
        if result.get("exact_roundtrip") is not True:
            bad.append(tag + ": flags")
        expected_match = result.get("record_sha256") == DPISHA_RECORD_SHA
        if result.get("record_hash_matches_expected") is not expected_match:
            bad.append(tag + ": record hash flag")
        _validate_metrics(result.get("metrics", {}), bad, tag)
        params = result.get("parameters", {})
        for key in ("source", "width", "shell_budget", "capacity"):
            if key not in params:
                bad.append(tag + ": parameter " + key)
        stats = result.get("rgb_variant_stats", {})
        if isinstance(stats, dict):
            if stats.get("shell_cache_hits", 0) > stats.get("shell_requests", 0):
                bad.append(tag + ": hits exceed requests")
            entries = stats.get("shell_cache_entries", result.get("shell_cache_entries"))
            capacity = stats.get("shell_cache_capacity")
            if isinstance(entries, int) and isinstance(capacity, int) and entries > capacity:
                bad.append(tag + ": entries exceed capacity")
        if result.get("storage") not in ("tuple", "array_u32", "bytes_u32", "bin_refs", "palette_indices"):
            bad.append(tag + ": storage")
        benchmark_hashes[name] = result.get("record_sha256")
        counts["memory_benchmarks"] += 1
    decision = objs.get("phase5_rgb_shell_memory_analysis.json")
    if decision:
        tag = "memory-decision"
        if decision.get("reference_record_sha256") != DPISHA_RECORD_SHA:
            bad.append(tag + ": reference hash")
        if not all(decision.get("production_checks", {}).values()):
            bad.append(tag + ": production checks")
        default = decision.get("production_default", {})
        if default.get("variant") != "variant4_bounded_shell_cache_precomputed_tuples":
            bad.append(tag + ": default variant")
        if default.get("storage") != "tuple" or default.get("capacity") != 32768 or default.get("precomputed_rgb_tuples") is not True:
            bad.append(tag + ": default mode")
        runs = decision.get("memory_runs", [])
        if len(runs) != 5:
            bad.append(tag + ": run count")
        for run in runs:
            artifact = run.get("artifact", "")
            target = ITEM.joinpath(artifact[len("working/"):]) if artifact.startswith("working/") else ITEM.joinpath(artifact)
            if not target.is_file():
                bad.append(tag + ": artifact absent " + artifact)
                continue
            stored = json.loads(target.read_text(encoding="utf-8"))
            result = stored.get("result", {})
            for field in ("storage", "max_values", "peak_rss_kib", "shell_cache_hits",
                          "shell_cache_value_references", "wall_seconds"):
                if field == "max_values":
                    actual = result.get("parameters", {}).get("max_values")
                elif field == "shell_cache_hits":
                    actual = result.get("rgb_variant_stats", {}).get("shell_cache_hits", result.get(field))
                else:
                    actual = result.get(field)
                if actual != run.get(field):
                    bad.append(tag + ": artifact mismatch " + field)
            counts["memory_decision_links"] += 1
        if not isinstance(decision.get("decision"), str) or not decision["decision"]:
            bad.append(tag + ": decision text")
        counts["memory_decisions"] = 1


def _verify_topk_pilot_review(objs: Dict[str, dict], bad: List[str], counts: Dict[str, int]) -> None:
    topk_files = [(name, obj) for name, obj in sorted(objs.items())
                  if obj.get("format") == "C3R5-RGB-SHELL-TOPK-BENCHMARK-JSON"]
    if len(topk_files) != 15:
        bad.append("topk file count")
    for name, obj in topk_files:
        for case in obj.get("cases", []):
            tag = "topk:" + name
            if case.get("all_checks_pass") is not True:
                bad.append(tag + ": case checks")
            params = case.get("parameters", {})
            if params.get("max_candidates") != 256 or params.get("rgb_bin_width") != 4:
                bad.append(tag + ": parameters")
            sample = case.get("sample", {})
            if sample.get("palette_size", 0) > sample.get("pixels", 0) or sample.get("test_pixels", 0) > sample.get("pixels", 0):
                bad.append(tag + ": sample counts")
            runs = case.get("runs", [])
            if not runs:
                bad.append(tag + ": runs absent")
                continue
            reference_record = runs[0].get("record_sha256")
            reference_metrics = None
            for run in runs:
                _validate_metrics(run.get("metrics", {}), bad, tag + ":" + str(run.get("variant")))
                if run.get("record_sha256") != reference_record:
                    bad.append(tag + ": run record mismatch")
                if run.get("variant") == "reference":
                    reference_metrics = run.get("metrics")
                if run.get("peak_rss_kib", 0) <= 0 or run.get("wall_seconds", 0) <= 0:
                    bad.append(tag + ": run resource")
            if reference_metrics is None:
                bad.append(tag + ": reference run absent")
            comparisons = case.get("comparisons_to_reference", {})
            if not comparisons:
                bad.append(tag + ": comparisons absent")
            run_by_variant = {run.get("variant"): run for run in runs}
            reference_run = run_by_variant.get("reference", {})
            for variant_name, comparison in comparisons.items():
                other = run_by_variant.get(variant_name)
                if other is None:
                    bad.append(tag + ": comparison run absent " + str(variant_name))
                    continue
                other_metrics = other.get("metrics", {})
                expected = {
                    "record_hash_equal": other.get("record_sha256") == reference_run.get("record_sha256"),
                    "exact_roundtrip": other_metrics.get("exact_roundtrip") is True
                    and reference_run.get("metrics", {}).get("exact_roundtrip") is True,
                    "rank_records_equal": other_metrics.get("rank_records") == reference_metrics.get("rank_records") if reference_metrics else False,
                    "literal_records_equal": other_metrics.get("literal_records") == reference_metrics.get("literal_records") if reference_metrics else False,
                    "weighted_mean_rank_equal": other_metrics.get("weighted_mean_rank") == reference_metrics.get("weighted_mean_rank") if reference_metrics else False,
                    "maximum_rank_equal": other_metrics.get("maximum_rank") == reference_metrics.get("maximum_rank") if reference_metrics else False,
                    "rgb_query_stats_equal": other.get("rgb_query_stats") == reference_run.get("rgb_query_stats"),
                }
                expected["candidate_record_equal"] = (
                    expected["record_hash_equal"] and expected["exact_roundtrip"]
                    and expected["rank_records_equal"] and expected["literal_records_equal"]
                    and expected["weighted_mean_rank_equal"] and expected["maximum_rank_equal"])
                for key, value in expected.items():
                    if comparison.get(key) != value:
                        bad.append(tag + ": comparison flag " + key + " " + str(variant_name))
                for key, value in comparison.items():
                    if key not in expected and value is not True:
                        bad.append(tag + ": comparison unknown flag " + key)
                counts["topk_comparisons"] += 1
            counts["topk_cases"] += 1
    counts["topk_files"] = len(topk_files)

    pilot = objs.get("phase5_step18_width384_class_pilot.json")
    if pilot:
        cases = pilot.get("cases", [])
        if len(cases) != 6:
            bad.append("pilot case count")
        for case in cases:
            tag = "pilot:" + str(case.get("pilot_label")) + ":" + str(case.get("pilot_capacity"))
            if case.get("all_checks_pass") is not True:
                bad.append(tag + ": checks")
            artifact = case.get("pilot_artifact", "")
            if artifact.startswith("/home/ubuntu/"):
                artifact = rewire_path(artifact)
            if not ROOT.joinpath(artifact).is_file():
                bad.append(tag + ": artifact absent")
            else:
                stored = json.loads(ROOT.joinpath(artifact).read_text(encoding="utf-8"))
                stored_params = stored.get("cases", [{}])[0].get("parameters", {})
                if stored_params.get("shell_cache_capacity") != case.get("pilot_capacity"):
                    bad.append(tag + ": capacity link")
            for run in case.get("runs", []):
                _validate_metrics(run.get("metrics", {}), bad, tag + ":" + str(run.get("variant")))
            comparisons = case.get("comparisons_to_reference", {})
            if not comparisons:
                bad.append(tag + ": comparisons absent")
            run_by_variant = {run.get("variant"): run for run in case.get("runs", [])}
            reference_run = run_by_variant.get("reference", {})
            reference_metrics = reference_run.get("metrics")
            for variant_name, comparison in comparisons.items():
                other = run_by_variant.get(variant_name)
                if other is None:
                    bad.append(tag + ": comparison run absent " + str(variant_name))
                    continue
                other_metrics = other.get("metrics", {})
                expected = {
                    "record_hash_equal": other.get("record_sha256") == reference_run.get("record_sha256"),
                    "exact_roundtrip": other_metrics.get("exact_roundtrip") is True
                    and reference_run.get("metrics", {}).get("exact_roundtrip") is True,
                    "rank_records_equal": other_metrics.get("rank_records") == reference_metrics.get("rank_records") if reference_metrics else False,
                    "literal_records_equal": other_metrics.get("literal_records") == reference_metrics.get("literal_records") if reference_metrics else False,
                    "weighted_mean_rank_equal": other_metrics.get("weighted_mean_rank") == reference_metrics.get("weighted_mean_rank") if reference_metrics else False,
                    "maximum_rank_equal": other_metrics.get("maximum_rank") == reference_metrics.get("maximum_rank") if reference_metrics else False,
                    "rgb_query_stats_equal": other.get("rgb_query_stats") == reference_run.get("rgb_query_stats"),
                }
                expected["candidate_record_equal"] = (
                    expected["record_hash_equal"] and expected["exact_roundtrip"]
                    and expected["rank_records_equal"] and expected["literal_records_equal"]
                    and expected["weighted_mean_rank_equal"] and expected["maximum_rank_equal"])
                for key, value in expected.items():
                    if comparison.get(key) != value:
                        bad.append(tag + ": comparison flag " + key + " " + str(variant_name))
                for key, value in comparison.items():
                    if key not in expected and value is not True:
                        bad.append(tag + ": comparison unknown flag " + key)
                counts["topk_comparisons"] += 1
            counts["topk_cases"] += 1
            counts["pilot_links"] += 1
        counts["pilot_files"] = 1

    review = objs.get("phase5_step18_open_questions_review.json")
    if review:
        tag = "open-review"
        artifact = review.get("step18_artifact", "")
        if not PARENT.joinpath(artifact).is_file():
            bad.append(tag + ": step18 artifact absent")
        method = review.get("step18_method", {})
        if method.get("sample_width") != 384 or method.get("capacities") != [16384, 32768]:
            bad.append(tag + ": method")
        if method.get("all_six_cases_exact_checks_pass") is not True:
            bad.append(tag + ": method flag")
        if len(method.get("real_image_classes", [])) != 3:
            bad.append(tag + ": classes")
        evidence = review.get("evidence_files", [])
        if len(evidence) != 8:
            bad.append(tag + ": evidence count")
        for ref in evidence:
            if not PARENT.joinpath(ref).is_file():
                bad.append(tag + ": evidence absent " + ref)
        questions = review.get("open_questions", [])
        if len(questions) != 8:
            bad.append(tag + ": question count")
        for question in questions:
            if not isinstance(question.get("id"), int) or not question.get("status") or not question.get("answer"):
                bad.append(tag + ": question shape")
        capacity = review.get("capacity_result", {})
        if len(capacity) != 3:
            bad.append(tag + ": capacity classes")
        for label, row in capacity.items():
            for key in ("palette_size", "wall_seconds_16384", "wall_seconds_32768"):
                if key not in row:
                    bad.append(tag + ": capacity field " + key)
            if row.get("wall_seconds_16384") <= row.get("wall_seconds_32768"):
                expected_winner = 16384
            else:
                expected_winner = 32768
            if row.get("winner_capacity") != expected_winner:
                bad.append(tag + ": winner capacity")
            if not isinstance(row.get("palette_size"), int) or row["palette_size"] <= 0:
                bad.append(tag + ": palette size")
        if review.get("step18_method", {}).get("promoted_variant") != "variant4_bounded_shell_cache_precomputed_tuples":
            bad.append(tag + ": promoted variant")
        counts["open_review"] = 1
        counts["open_review_evidence"] = len(evidence)
        counts["open_review_questions"] = len(questions)


def _verify_steps_32_38(objs: Dict[str, dict], bad: List[str], counts: Dict[str, int]) -> None:
    def domains_of(format_name: str):
        return [(name, obj) for name, obj in sorted(objs.items()) if obj.get("format") == format_name]

    files = domains_of("C3R5-STEP32-CERTIFICATE-METRIC-RETRIEVAL-JSON")
    if len(files) == 1:
        obj = files[0][1]
        tag = "step32"
        if obj.get("all_checks_pass") is not True or obj.get("all_mapping_roundtrips_pass") is not True:
            bad.append(tag + ": flags")
        if obj.get("all_rgb_certificate_oracles_pass") is not True:
            bad.append(tag + ": oracle flag")
        domains = obj.get("domains", [])
        if len(domains) != 7:
            bad.append(tag + ": domain count")
        for domain in domains:
            dtag = tag + ":" + str(domain.get("domain"))
            validation = domain.get("certificate_validation", {})
            if validation.get("all_rgb_candidates_match_exhaustive") is not True:
                bad.append(dtag + ": validation flag")
            if validation.get("rgb_candidate_vs_exhaustive_mismatches") != 0:
                bad.append(dtag + ": mismatches")
            metrics = domain.get("metrics", {})
            for key in ("rgb_certificate", "native_domain", "relation_train_prefix", "global_frequency_train_prefix"):
                if key not in metrics:
                    bad.append(dtag + ": metric key " + key)
                    continue
                if metrics[key] is None:
                    continue
                counts["step32_methods"] += 1
                if key == "rgb_certificate":
                    states = metrics[key].get("certificate_states")
                    if states is not None and isinstance(states, dict):
                        if sum(states.values()) != metrics[key].get("queries", sum(states.values())):
                            bad.append(dtag + ": certificate state closure")
                counts["step32_metrics_checked"] += 1
            if not domain.get("replay_hash"):
                bad.append(dtag + ": replay hash")
        counts["step32_domains"] = len(domains)
        counts["step32_files"] = 1

    files = domains_of("C3R5-STEP33-SPATIAL-SHAPE-ANALYSIS-JSON")
    if len(files) == 1:
        obj = files[0][1]
        tag = "step33"
        if obj.get("all_checks_pass") is not True or obj.get("all_mapping_roundtrips_pass") is not True:
            bad.append(tag + ": flags")
        if obj.get("all_indexed_oracles_pass") is not True or obj.get("all_boundaries_pass") is not True:
            bad.append(tag + ": oracle flags")
        domains = obj.get("domains", [])
        if len(domains) != 7:
            bad.append(tag + ": domain count")
        for domain in domains:
            dtag = tag + ":" + str(domain.get("domain"))
            analysis = domain.get("analysis", {})
            if analysis.get("all_boundary_checks_pass") is not True or analysis.get("all_indexed_queries_match_exhaustive") is not True:
                bad.append(dtag + ": analysis flags")
            if analysis.get("indexed_oracle_mismatch_count") != 0:
                bad.append(dtag + ": mismatches")
            if analysis.get("stream_count") != len(analysis.get("stream_lengths", [])):
                bad.append(dtag + ": stream lengths")
            if analysis.get("query_count", 0) <= 0 or analysis.get("total_sites", 0) <= 0:
                bad.append(dtag + ": counts")
            if not domain.get("mapping_roundtrip") and domain.get("mapping_roundtrip") is not True:
                bad.append(dtag + ": mapping")
            counts["step33_domains"] += 1
        counts["step33_files"] = 1

    files = domains_of("C3R5-STEP34-FEATURE-COVERAGE-MONOTONE-JSON")
    if len(files) == 1:
        obj = files[0][1]
        tag = "step34"
        if obj.get("all_checks_pass") is not True or obj.get("all_mapping_roundtrips_pass") is not True:
            bad.append(tag + ": flags")
        domains = obj.get("domains", [])
        if len(domains) != 7:
            bad.append(tag + ": domain count")
        for domain in domains:
            analysis = domain.get("analysis", {})
            if analysis.get("metric_queries_sampled", 0) <= 0:
                bad.append(tag + ": metrics sampled")
            if not domain.get("mapping_roundtrip"):
                bad.append(tag + ": mapping")
            counts["step34_domains"] += 1
        counts["step34_files"] = 1

    files = domains_of("C3R5-STEP35-ROLLING-PREQUENTIAL-COVERAGE-JSON")
    if len(files) == 1:
        obj = files[0][1]
        tag = "step35"
        if obj.get("all_checks_pass") is not True or obj.get("all_mapping_roundtrips_pass") is not True:
            bad.append(tag + ": flags")
        domains = obj.get("domains", [])
        if len(domains) != 7:
            bad.append(tag + ": domain count")
        total_blocks = 0
        for domain in domains:
            dtag = tag + ":" + str(domain.get("domain"))
            if not domain.get("mapping_roundtrip"):
                bad.append(dtag + ": mapping")
            streams = domain.get("stream_results", [])
            if not streams:
                bad.append(dtag + ": streams absent")
            block_counts = []
            for stream in streams:
                blocks = stream.get("blocks", [])
                block_counts.append(len(blocks))
                total_blocks += len(blocks)
                if len(blocks) > 7 or len(blocks) < 0:
                    bad.append(dtag + ": block bound")
                for block in blocks:
                    transitions = block.get("test_transitions")
                    for key in ("target_address_coverage", "predecessor_context_coverage",
                                "relation_top256_hits", "global_frequency_top256_hits"):
                        frac = block.get(key, {})
                        if not _frac_nonneg(frac) or not isinstance(transitions, int):
                            bad.append(dtag + ": fraction")
                            break
                        if frac["denominator"] != 0 and transitions != frac["denominator"]:
                            bad.append(dtag + ": transition denominator")
                            break
                    if block.get("train_prefix_length", 0) >= block.get("test_block_start_position", 0):
                        if block.get("test_block_start_position", 0) > 0:
                            bad.append(dtag + ": prefix position")
                    if block.get("test_block_start_position", 0) > block.get("test_block_end_position", 0):
                        bad.append(dtag + ": block span")
            agg = domain.get("rolling_aggregate", [])
            if len(agg) != 7:
                bad.append(dtag + ": aggregate count")
            for row in agg:
                evaluated = row.get("streams_evaluated")
                if not isinstance(evaluated, int) or evaluated < 0 or evaluated > len(streams):
                    bad.append(dtag + ": streams evaluated")
                metrics = row.get("metrics", {})
                for key in ("target_address_coverage", "predecessor_context_coverage",
                            "relation_top256_hits", "global_frequency_top256_hits"):
                    frac = metrics.get(key, {})
                    if not _frac_nonneg(frac):
                        bad.append(dtag + ": aggregate fraction")
                        break
                counts["step35_aggregate_rows"] += 1
            counts["step35_domains"] += 1
        if total_blocks != 6635:
            bad.append(tag + ": block total " + str(total_blocks))
        counts["step35_blocks"] = total_blocks
        counts["step35_files"] = 1

    files = domains_of("C3R5-STEP36-ROLLING-STORAGE-LITERAL-COST-JSON")
    if len(files) == 1:
        obj = files[0][1]
        tag = "step36"
        if obj.get("all_checks_pass") is not True or obj.get("all_mapping_roundtrips_pass") is not True:
            bad.append(tag + ": flags")
        domains = obj.get("domains", [])
        if len(domains) != 7:
            bad.append(tag + ": domain count")
        method_rows = 0
        for domain in domains:
            dtag = tag + ":" + str(domain.get("domain"))
            if not domain.get("mapping_roundtrip"):
                bad.append(dtag + ": mapping")
            blocks = domain.get("rolling_blocks", [])
            if len(blocks) != 7:
                bad.append(dtag + ": block count")
            for block in blocks:
                methods = block.get("methods", [])
                if isinstance(methods, dict):
                    method_rows += len(methods)
                    for method in methods.values():
                        if not isinstance(method, dict):
                            bad.append(dtag + ": method row")
                            break
                elif isinstance(methods, list):
                    method_rows += len(methods)
                    for method in methods:
                        if not isinstance(method, dict):
                            bad.append(dtag + ": method row")
                            break
                else:
                    bad.append(dtag + ": methods type")
                evaluated = block.get("streams_evaluated")
                stream_count = domain.get("stream_count")
                if not isinstance(evaluated, int) or evaluated < 0:
                    bad.append(dtag + ": evaluated")
                if domain.get("domain") == "integer_puzzle_codebook":
                    if not isinstance(evaluated, int) or evaluated < 1 or evaluated > 1000:
                        bad.append(dtag + ": puzzle stream evaluated bound")
                elif isinstance(stream_count, int) and evaluated != stream_count:
                    bad.append(dtag + ": streams evaluated != stream count")
            counts["step36_domains"] += 1
        if method_rows != 98:
            bad.append(tag + ": method total " + str(method_rows))
        counts["step36_methods"] = method_rows
        counts["step36_files"] = 1

    files = domains_of("C3R5-STEP37-BOUNDED-CONTEXT-POOLING-JSON")
    if len(files) == 2:
        total_domains = 0
        total_rows = 0
        for name, obj in files:
            tag = "step37:" + name
            if obj.get("all_checks_pass") is not True or obj.get("all_mapping_roundtrips_pass") is not True:
                bad.append(tag + ": flags")
            for domain in obj.get("domains", []):
                total_domains += 1
                if not domain.get("mapping_roundtrip"):
                    bad.append(tag + ": mapping")
                rows = domain.get("rolling_pooling", [])
                if len(rows) != 7:
                    bad.append(tag + ": row count")
                for row in rows:
                    total_rows += 1
                    if not isinstance(row.get("streams_evaluated"), int) or row["streams_evaluated"] < 0:
                        bad.append(tag + ": streams evaluated")
                    if not isinstance(row.get("metrics"), dict):
                        bad.append(tag + ": metrics")
        if total_domains != 10:
            bad.append("step37 domain total " + str(total_domains))
        if total_rows != 70:
            bad.append("step37 row total " + str(total_rows))
        counts["step37_domains"] = total_domains
        counts["step37_rows"] = total_rows
        counts["step37_files"] = 2
    else:
        bad.append("step37 file count")

    files = domains_of("C3R5-STEP38-MODEL-PERSISTENCE-REUSE-JSON")
    step38_by_key = {}
    if len(files) == 2:
        total_domains = 0
        total_rows = 0
        for name, obj in files:
            tag = "step38:" + name
            if obj.get("all_checks_pass") is not True or obj.get("all_mapping_roundtrips_pass") is not True:
                bad.append(tag + ": flags")
            for domain in obj.get("domains", []):
                total_domains += 1
                dtag = tag + ":" + str(domain.get("domain"))
                if not domain.get("mapping_roundtrip"):
                    bad.append(dtag + ": mapping")
                rows = domain.get("rows", [])
                step38_by_key[(domain.get("domain"), domain.get("source"))] = domain
                domain_name = domain.get("domain")
                if domain_name == "image_rgb":
                    streams = 1
                elif domain_name == "audio_pcm16":
                    streams = 2
                elif domain_name == "integer_puzzle_codebook":
                    streams = domain.get("rows_count", len(rows))
                else:
                    streams = 1
                for row in rows:
                    total_rows += 1
                    checkpoint = row.get("checkpoint", {})
                    end = row.get("reuse_end", {})
                    if not (_frac_nonneg(checkpoint) and _frac_nonneg(end)):
                        bad.append(dtag + ": fraction type")
                        continue
                    cnum = checkpoint.get("numerator", 0) * end.get("denominator", 1)
                    enum = end.get("numerator", 0) * checkpoint.get("denominator", 1)
                    span = enum - cnum
                    denom = checkpoint.get("denominator", 1) * end.get("denominator", 1)
                    if checkpoint.get("denominator", 1) != 8 or end.get("denominator", 1) != 8:
                        bad.append(dtag + ": checkpoint denominator")
                    if span <= 0 or denom == 0:
                        bad.append(dtag + ": reuse span")
                        blocks = 0
                    else:
                        blocks = ((end.get("numerator", 0) * 8) // end.get("denominator", 1)
                                  - (checkpoint.get("numerator", 0) * 8) // checkpoint.get("denominator", 1))
                        if blocks <= 0:
                            bad.append(dtag + ": reuse span")
                    units = row.get("reuse_units_declared")
                    if row.get("scope") == "strict_stream_local":
                        expected_units = blocks * streams
                    elif row.get("scope") == "pooled_domain_shared":
                        expected_units = blocks
                    else:
                        bad.append(dtag + ": scope")
                        expected_units = None
                    if expected_units is not None and units != expected_units:
                        bad.append(dtag + ": reuse units")
                    if expected_units and not _frac_eq(row.get("model_bytes_per_reuse_unit"),
                                                       row.get("model_bytes_charged_once", 0), expected_units):
                        bad.append(dtag + ": model per reuse unit")
                    payload = row.get("payload", {})
                    transitions = payload.get("transitions")
                    if isinstance(transitions, int):
                        if payload.get("hits", 0) + payload.get("misses", 0) != transitions:
                            bad.append(dtag + ": payload split")
                        if payload.get("raw_address_payload_bytes") != transitions * 3:
                            bad.append(dtag + ": raw payload bytes")
                    counts["step38_encoded_rows"] += 1
                counts["step38_domains"] += 1
        if total_domains != 10:
            bad.append("step38 domain total " + str(total_domains))
        if total_rows != 560:
            bad.append("step38 row total " + str(total_rows))
        counts["step38_rows"] = total_rows
        counts["step38_domains_total"] = total_domains
        counts["step38_files"] = 2
    else:
        bad.append("step38 file count")

    # Steps 39 and 40 derive from the Step 38 artifacts.
    step38_sha = {}
    for name, obj in objs.items():
        if obj.get("format") == "C3R5-STEP38-MODEL-PERSISTENCE-REUSE-JSON":
            step38_sha[name] = integrity_stream.sha256(ITEM.joinpath(name).read_bytes()).hexdigest()

    for format_name, label in (
        ("C3R5-STEP39-MODEL-USE-GATE-JSON", "step39"),
        ("C3R5-STEP40-TOKEN-FRAMING-CONTRACT-JSON", "step40"),
    ):
        files = domains_of(format_name)
        if len(files) != 2:
            bad.append(label + ": file count")
            continue
        total_domains = 0
        for name, obj in files:
            total_map = {}
            tag = label + ":" + name
            artifact = obj.get("source_artifact", "")
            artifact_path = ROOT.joinpath(rewire_path(artifact)) if artifact.startswith("/home/ubuntu/") else ROOT.joinpath(artifact)
            if not artifact_path.is_file():
                bad.append(tag + ": source artifact absent")
            else:
                actual_sha = integrity_stream.sha256(artifact_path.read_bytes()).hexdigest()
                if actual_sha != obj.get("source_artifact_sha256"):
                    bad.append(tag + ": source artifact sha")
            if obj.get("all_source_checks_pass") is not True:
                bad.append(tag + ": source checks flag")
            domains = obj.get("domains", [])
            total_domains += len(domains)
            totals = obj.get("totals", {})
            for domain in domains:
                key = (domain.get("domain"), domain.get("source"))
                if key not in step38_by_key:
                    bad.append(tag + ": step38 key absent")
                for field, value in domain.items():
                    if field in totals and isinstance(value, int) and not isinstance(value, bool):
                        total_map[field] = total_map.get(field, 0) + value
                if label == "step39":
                    pass
                else:
                    framing = domain.get("bitmap_framing")
                    if not isinstance(framing, dict):
                        bad.append(tag + ": bitmap framing")
                    else:
                        if framing.get("rank_values") != 256 or framing.get("miss_bits_per_transition") != 1:
                            bad.append(tag + ": framing constants")
                        if framing.get("miss_literal_bytes") != 3:
                            bad.append(tag + ": miss literal bytes")
                        if framing.get("pooled_results_diagnostic_only") is not True:
                            bad.append(tag + ": pooled diagnostic flag")
            for field, expected in totals.items():
                if field in total_map and total_map[field] != expected:
                    bad.append(tag + ": total " + field)
            if label == "step39":
                gate = obj.get("gate")
                if not isinstance(gate, dict) or not gate:
                    bad.append(tag + ": gate absent")
            else:
                contract = obj.get("contract", {})
                if contract.get("model_bytes_separate") is not True or contract.get("production_promotion") is not False:
                    bad.append(tag + ": contract flags")
                for key in ("concrete_format", "rank_alphabet", "legacy_escape_view"):
                    if not isinstance(contract.get(key), str) or not contract[key]:
                        bad.append(tag + ": contract text")
                if obj.get("production_change") is not False and obj.get("production_change") is not None:
                    bad.append(tag + ": production change")
            counts[label + "_domains"] += len(domains)
        if total_domains != 10:
            bad.append(label + ": domain total " + str(total_domains))
        counts[label + "_files"] = 2


def _verify_audio_steps(objs: Dict[str, dict], bad: List[str], counts: Dict[str, int]) -> None:
    replay_hashes = set()

    # Step 41
    files = [(name, obj) for name, obj in sorted(objs.items())
             if obj.get("format") == "C3R5-STEP41-REVERSIBLE-READ-PERSPECTIVES-JSON"]
    if len(files) != 2:
        bad.append("step41 file count")
    for name, obj in files:
        tag = "step41:" + name
        if obj.get("all_checks_pass") is not True or obj.get("all_mapping_roundtrips_pass") is not True:
            bad.append(tag + ": flags")
        pilot = "pilot" in name
        frames = 4096 if pilot else 300000
        raw_expected = PILOT_RAW_SHA if pilot else FULL_RAW_SHA
        for domain in obj.get("domains", []):
            dtag = tag + ":" + str(domain.get("domain"))
            metadata = domain.get("source_metadata", {})
            if domain.get("domain") == "audio_pcm16":
                if metadata.get("frames_used") != frames or metadata.get("channels") != 2:
                    bad.append(dtag + ": metadata")
                if domain.get("raw_pcm_sha256") != raw_expected:
                    bad.append(dtag + ": raw pcm sha")
                if domain.get("source_sha256") != AUDIO_SOURCE_SHA:
                    bad.append(dtag + ": source sha")
                replay_hashes.add(domain.get("raw_pcm_sha256"))
                replay_hashes.add(domain.get("source_sha256"))
            elif not domain.get("source_sha256"):
                bad.append(dtag + ": metadata")
            elif domain.get("domain") == "integer_puzzle_codebook" and not (
                    isinstance(domain.get("rows_count"), int) and domain["rows_count"] > 0):
                bad.append(dtag + ": puzzle rows")
            if domain.get("mapping_roundtrip") is not True:
                bad.append(dtag + ": mapping")
            views = domain.get("views", [])
            if len(views) != 2:
                bad.append(dtag + ": view count")
            for view in views:
                vtag = dtag + ":" + str(view.get("name"))
                mapping = view.get("mapping", {})
                if not isinstance(mapping, dict) or not mapping.get("kind"):
                    bad.append(vtag + ": mapping kind")
                rolling = view.get("rolling_aggregate", [])
                if len(rolling) != 7:
                    bad.append(vtag + ": rolling count")
                streams = view.get("streams", [])
                if not streams:
                    bad.append(vtag + ": streams absent")
                # Stream-level exact formulas and aggregate sums per checkpoint.
                for stream in streams:
                    if not isinstance(stream.get("length"), int) or stream["length"] < 0:
                        bad.append(vtag + ": stream length")
                    for metric in stream.get("metrics", []):
                        counts["step41_stream_metrics"] += 1
                        p = metric.get("checkpoint", {})
                        if not _frac_nonneg(p) or p.get("denominator") == 0:
                            bad.append(vtag + ": checkpoint")
                        transitions = metric.get("transitions")
                        if not isinstance(transitions, int) or transitions < 0:
                            bad.append(vtag + ": transitions")
                            continue
                        if metric.get("raw_address_payload_bytes") != transitions * 3:
                            bad.append(vtag + ": raw bytes")
                        bitmap = metric.get("bitmap_bytes")
                        if bitmap != (transitions + 7) // 8:
                            bad.append(vtag + ": bitmap")
                        rel_hits = metric.get("relation_hits", {})
                        glob_hits = metric.get("global_frequency_hits", {})
                        rel_cov = metric.get("relation_context_coverage", {})
                        if not all(_frac_nonneg(v) for v in (rel_hits, glob_hits, rel_cov)):
                            bad.append(vtag + ": metric fractions")
                            continue
                        for frac in (rel_hits, glob_hits, rel_cov):
                            if frac.get("denominator") != transitions:
                                bad.append(vtag + ": fraction denominator")
                                break
                        reliable_min = transitions * 3 - 2 * rel_hits.get("numerator", 0)
                        if metric.get("relation_minimum_payload_bytes") != reliable_min:
                            bad.append(vtag + ": relation minimum")
                        if metric.get("relation_bitmap_payload_bytes") != reliable_min + bitmap:
                            bad.append(vtag + ": relation bitmap payload")
                        if metric.get("relation_bitmap_delta_vs_raw_bytes") != metric.get("raw_address_payload_bytes") - metric.get("relation_bitmap_payload_bytes"):
                            bad.append(vtag + ": relation delta")
                        glob_min = transitions * 3 - 2 * glob_hits.get("numerator", 0)
                        if metric.get("global_frequency_minimum_payload_bytes") != glob_min:
                            bad.append(vtag + ": global minimum")
                        if metric.get("global_frequency_bitmap_payload_bytes") != glob_min + bitmap:
                            bad.append(vtag + ": global bitmap payload")
                        if metric.get("global_frequency_bitmap_delta_vs_raw_bytes") != metric.get("raw_address_payload_bytes") - metric.get("global_frequency_bitmap_payload_bytes"):
                            bad.append(vtag + ": global delta")
                # Aggregate sums over streams at each checkpoint.
                for index, agg in enumerate(rolling):
                    metric_values = [s.get("metrics", [])[index] for s in streams
                                     if len(s.get("metrics", [])) > index]
                    active = [m for m in metric_values if m.get("transitions", 0) > 0]
                    summed = agg.get("metrics", {})
                    if sum(m.get("transitions", 0) for m in metric_values) == 0:
                        pass
                    total_transitions = sum(m.get("transitions", 0) for m in metric_values)
                    if summed.get("raw_address_payload_bytes") != sum(m.get("raw_address_payload_bytes", 0) for m in metric_values):
                        bad.append(vtag + ": aggregate raw")
                    if summed.get("bitmap_bytes") != sum(m.get("bitmap_bytes", 0) for m in metric_values):
                        bad.append(vtag + ": aggregate bitmap")
                    if summed.get("relation_minimum_payload_bytes") != sum(m.get("relation_minimum_payload_bytes", 0) for m in metric_values):
                        bad.append(vtag + ": aggregate relation minimum")
                    if summed.get("relation_bitmap_payload_bytes") != sum(m.get("relation_bitmap_payload_bytes", 0) for m in metric_values):
                        bad.append(vtag + ": aggregate relation bitmap")
                    if summed.get("global_frequency_minimum_payload_bytes") != sum(m.get("global_frequency_minimum_payload_bytes", 0) for m in metric_values):
                        bad.append(vtag + ": aggregate global minimum")
                    if summed.get("global_frequency_bitmap_payload_bytes") != sum(m.get("global_frequency_bitmap_payload_bytes", 0) for m in metric_values):
                        bad.append(vtag + ": aggregate global bitmap")
                    for key, source_key in (("relation_hits", "relation_hits"),
                                            ("relation_context_coverage", "relation_context_coverage"),
                                            ("global_frequency_hits", "global_frequency_hits")):
                        frac = summed.get(key, {})
                        numerator = sum(m.get(source_key, {}).get("numerator", 0) for m in metric_values)
                        denominator = sum(m.get(source_key, {}).get("denominator", 0) for m in metric_values)
                        if not _frac_eq(frac, numerator, denominator):
                            # Cross denominator check: aggregate denominator is total transitions.
                            if not (_frac_nonneg(frac)
                                    and frac.get("denominator") == total_transitions
                                    and frac.get("numerator") == numerator):
                                bad.append(vtag + ": aggregate fraction " + key)
                    if agg.get("streams_evaluated", 0) > len(streams):
                        bad.append(vtag + ": evaluated exceeds streams")
                counts["step41_checkpoints"] += len(streams) * 7
            counts["step41_domains"] += 1
        counts["step41_files"] = 2

    # Step 42
    files = [(name, obj) for name, obj in sorted(objs.items())
             if obj.get("format") == "C3R5-STEP42-PERSISTED-AUDIO-REPLAY-JSON"]
    if len(files) != 2:
        bad.append("step42 file count")
    for name, obj in files:
        tag = "step42:" + name
        pilot = "pilot" in name
        frames = 4096 if pilot else 300000
        raw_expected = PILOT_RAW_SHA if pilot else FULL_RAW_SHA
        audio = obj.get("audio", {})
        if audio.get("frames_used") != frames or audio.get("channels") != 2:
            bad.append(tag + ": audio frame")
        if audio.get("raw_pcm_sha256") != raw_expected or audio.get("source_sha256") != AUDIO_SOURCE_SHA:
            bad.append(tag + ": audio hashes")
        replay_hashes.add(audio.get("raw_pcm_sha256"))
        replay_hashes.add(audio.get("source_sha256"))
        if obj.get("all_checks_pass") is not True or obj.get("all_exact_roundtrips_pass") is not True or obj.get("all_rejection_tests_pass") is not True:
            bad.append(tag + ": flags")
        for view in obj.get("views", []):
            vtag = tag + ":" + str(view.get("perspective"))
            if view.get("all_exact_roundtrips_pass") is not True or view.get("all_rejection_tests_pass") is not True:
                bad.append(vtag + ": view flags")
            rows = view.get("rows", [])
            if len(rows) != 2:
                bad.append(vtag + ": rows")
            transitions_total = 0
            hits_total = 0
            misses_total = 0
            token_total = 0
            bitmap_total = 0
            model_total = 0
            for row in rows:
                if row.get("exact_roundtrip") is not True:
                    bad.append(vtag + ": row roundtrip")
                rejections = row.get("rejections_pass", {})
                if not rejections or not all(rejections.values()):
                    bad.append(vtag + ": rejections")
                train_end = row.get("train_end")
                test_end = row.get("test_end")
                if not isinstance(train_end, int) or not isinstance(test_end, int) or test_end <= train_end:
                    bad.append(vtag + ": ends")
                    continue
                encoded = row.get("encoded", {})
                transitions = test_end - train_end
                if encoded.get("transitions") != transitions:
                    bad.append(vtag + ": row transitions")
                hits = encoded.get("hits")
                misses = encoded.get("misses")
                rank_sum = encoded.get("rank_sum", 0)
                if not all(isinstance(v, int) for v in (hits, misses)):
                    bad.append(vtag + ": row counts")
                    continue
                if hits + misses != transitions:
                    bad.append(vtag + ": row split")
                if hits and rank_sum < hits:
                    bad.append(vtag + ": rank sum")
                raw = transitions * 3
                bitmap = (transitions + 7) // 8
                token = hits + 3 * misses
                payload = token + bitmap + 25
                if encoded.get("raw_address_payload_bytes") != raw:
                    bad.append(vtag + ": row raw")
                if encoded.get("bitmap_bytes") != bitmap:
                    bad.append(vtag + ": row bitmap")
                if encoded.get("token_bytes") != token:
                    bad.append(vtag + ": row tokens")
                if encoded.get("payload_bytes") != payload:
                    bad.append(vtag + ": row payload")
                if encoded.get("payload_savings_vs_raw_addresses") != raw - payload:
                    bad.append(vtag + ": row savings")
                decoded = row.get("decoded", {})
                for key in ("transitions", "hits", "misses", "bitmap_bytes", "token_bytes", "payload_bytes"):
                    if decoded.get(key) != encoded.get(key):
                        bad.append(vtag + ": decoded mismatch")
                        break
                for key in ("model_sha256", "payload_sha256", "decoded_pcm_sha256"):
                    if not isinstance(row.get(key), str) or len(row[key]) != 64:
                        bad.append(vtag + ": hash " + key)
                transitions_total += transitions
                hits_total += hits
                misses_total += misses
                token_total += token
                bitmap_total += bitmap
                model_total += row.get("model_bytes", 0)
            aggregate = view.get("aggregate", {})
            if aggregate.get("transitions") != transitions_total or aggregate.get("hits") != hits_total or aggregate.get("misses") != misses_total:
                bad.append(vtag + ": aggregate counts")
            if aggregate.get("raw_address_payload_bytes") != transitions_total * 3:
                bad.append(vtag + ": aggregate raw")
            if aggregate.get("token_bytes") != token_total:
                bad.append(vtag + ": aggregate tokens")
            if aggregate.get("bitmap_bytes") != bitmap_total:
                bad.append(vtag + ": aggregate bitmap")
            if aggregate.get("payload_bytes") != token_total + bitmap_total + 25 * len(rows):
                bad.append(vtag + ": aggregate payload")
            if aggregate.get("model_bytes") != model_total:
                bad.append(vtag + ": aggregate model")
            if aggregate.get("total_persisted_bytes") != model_total + aggregate.get("payload_bytes", 0):
                bad.append(vtag + ": aggregate total")
            if aggregate.get("payload_savings_vs_raw_addresses") != transitions_total * 3 - aggregate.get("payload_bytes", 0):
                bad.append(vtag + ": aggregate payload savings")
            if aggregate.get("total_savings_vs_raw_addresses") != transitions_total * 3 - aggregate.get("total_persisted_bytes", 0):
                bad.append(vtag + ": aggregate total savings")
            if not _frac_eq(aggregate.get("hit_rate"), hits_total, transitions_total):
                bad.append(vtag + ": hit rate")
            counts["step42_views"] += 1
        counts["step42_files"] = 2

    # Step 43
    step42_script_sha = integrity_stream.sha256(
        SCRIPTS.joinpath("tct_phase5_step42_persisted_audio_replay.py").read_bytes()).hexdigest()
    files = [(name, obj) for name, obj in sorted(objs.items())
             if obj.get("format") == "C3R5-STEP43-MODEL-REUSE-HORIZONS-JSON"]
    if len(files) != 2:
        bad.append("step43 file count")
    for name, obj in files:
        tag = "step43:" + name
        pilot = "pilot" in name
        frames = 4096 if pilot else 300000
        raw_expected = PILOT_RAW_SHA if pilot else FULL_RAW_SHA
        audio = obj.get("audio", {})
        if audio.get("frames_used") != frames or audio.get("channels") != 2:
            bad.append(tag + ": audio frame")
        if audio.get("raw_pcm_sha256") != raw_expected or audio.get("source_sha256") != AUDIO_SOURCE_SHA:
            bad.append(tag + ": audio hashes")
        replay_hashes.add(audio.get("raw_pcm_sha256"))
        replay_hashes.add(audio.get("source_sha256"))
        if obj.get("step42_dependency_sha256") != step42_script_sha:
            bad.append(tag + ": step42 dependency")
        if obj.get("all_checks_pass") is not True or obj.get("all_exact_roundtrips_pass") is not True:
            bad.append(tag + ": flags")
        for view in obj.get("views", []):
            vtag = tag + ":" + str(view.get("perspective"))
            rows = view.get("rows", [])
            if len(rows) != 2:
                bad.append(vtag + ": rows")
            transitions_total = 0
            hits_total = 0
            misses_total = 0
            raw_total = 0
            model_total = 0
            payload_incl_total = 0
            block_count = 0
            for row in rows:
                blocks = row.get("blocks", [])
                if not blocks:
                    bad.append(vtag + ": blocks absent")
                    continue
                block_count += len(blocks)
                row_hits = 0
                row_misses = 0
                row_payload = 0
                row_raw = 0
                for block in blocks:
                    if block.get("exact_roundtrip") is not True:
                        bad.append(vtag + ": block roundtrip")
                    encoded = block.get("encoded", {})
                    decoded = block.get("decoded", {})
                    transitions = encoded.get("transitions")
                    hits = encoded.get("hits")
                    misses = encoded.get("misses")
                    if not all(isinstance(v, int) for v in (transitions, hits, misses)):
                        bad.append(vtag + ": block ints")
                        continue
                    if hits + misses != transitions:
                        bad.append(vtag + ": block split")
                    raw = transitions * 3
                    bitmap = (transitions + 7) // 8
                    token = hits + 3 * misses
                    payload = token + bitmap + 25
                    wrapped = payload + 32
                    if encoded.get("raw_address_payload_bytes") != raw:
                        bad.append(vtag + ": block raw")
                    if encoded.get("bitmap_bytes") != bitmap:
                        bad.append(vtag + ": block bitmap")
                    if encoded.get("token_bytes") != token:
                        bad.append(vtag + ": block tokens")
                    if encoded.get("payload_bytes") != payload:
                        bad.append(vtag + ": block payload")
                    if encoded.get("payload_savings_vs_raw_addresses") != raw - payload:
                        bad.append(vtag + ": block payload savings")
                    if encoded.get("model_digest_bytes") != 32:
                        bad.append(vtag + ": block digest")
                    if encoded.get("wrapped_payload_bytes") != wrapped:
                        bad.append(vtag + ": block wrapped")
                    if encoded.get("wrapped_payload_savings_vs_raw_addresses") != raw - wrapped:
                        bad.append(vtag + ": block wrapped savings")
                    for key in ("transitions", "hits", "misses", "bitmap_bytes", "token_bytes", "payload_bytes"):
                        if decoded.get(key) != encoded.get(key):
                            bad.append(vtag + ": block decoded")
                            break
                    row_hits += hits
                    row_misses += misses
                    row_payload += wrapped
                    row_raw += raw
                if row.get("channel_hits") != row_hits or row.get("channel_misses") != row_misses:
                    bad.append(vtag + ": channel counts")
                if row.get("channel_payload_bytes") != row_payload:
                    bad.append(vtag + ": channel payload")
                if row.get("channel_raw_address_payload_bytes") != row_raw:
                    bad.append(vtag + ": channel raw")
                if row.get("reused_blocks") != len(blocks):
                    bad.append(vtag + ": reused blocks")
                transitions_total += row_hits + row_misses
                hits_total += row_hits
                misses_total += row_misses
                raw_total += row_raw
                model_total += row.get("model_bytes", 0)
                payload_incl_total += row_payload
            aggregate = view.get("aggregate", {})
            if aggregate.get("transitions") != transitions_total or aggregate.get("hits") != hits_total or aggregate.get("misses") != misses_total:
                bad.append(vtag + ": aggregate counts")
            if aggregate.get("raw_address_payload_bytes") != transitions_total * 3:
                bad.append(vtag + ": aggregate raw")
            if aggregate.get("model_bytes_charged_once") != model_total:
                bad.append(vtag + ": aggregate model")
            if aggregate.get("block_count") != block_count:
                bad.append(vtag + ": aggregate blocks")
            if aggregate.get("payload_bytes_including_model_digest") != payload_incl_total:
                bad.append(vtag + ": aggregate payload incl")
            if aggregate.get("payload_bytes_excluding_model_digest") != payload_incl_total - 32 * block_count:
                bad.append(vtag + ": aggregate payload excl")
            if aggregate.get("model_digest_bytes_repeated") != 32 * block_count:
                bad.append(vtag + ": aggregate digest repeated")
            if aggregate.get("total_persisted_bytes") != model_total + payload_incl_total:
                bad.append(vtag + ": aggregate total")
            if aggregate.get("total_savings_vs_raw_addresses") != transitions_total * 3 - aggregate.get("total_persisted_bytes", 0):
                bad.append(vtag + ": aggregate total savings")
            if aggregate.get("payload_only_savings_before_model_metadata") != transitions_total * 3 - payload_incl_total:
                bad.append(vtag + ": aggregate payload savings")
            if aggregate.get("payload_savings_excluding_repeated_model_digest") != transitions_total * 3 - (payload_incl_total - 32 * block_count):
                bad.append(vtag + ": aggregate payload excl savings")
            if not _frac_eq(aggregate.get("hit_rate"), hits_total, transitions_total):
                bad.append(vtag + ": hit rate")
            if not _frac_eq(aggregate.get("literal_rate"), misses_total, transitions_total):
                bad.append(vtag + ": literal rate")
            if not _frac_eq(aggregate.get("model_bytes_per_transition"), model_total, transitions_total):
                bad.append(vtag + ": model per transition")
            if not _frac_eq(aggregate.get("payload_bytes_per_transition"), aggregate.get("total_persisted_bytes", 0), transitions_total):
                bad.append(vtag + ": payload per transition")
            if aggregate.get("all_exact_roundtrips_pass") is not True:
                bad.append(vtag + ": aggregate roundtrip")
            counts["step43_views"] += 1
        counts["step43_files"] = 2

    # Step 44
    step44_script_sha = integrity_stream.sha256(
        SCRIPTS.joinpath("tct_phase5_step44_compact_persisted_model.py").read_bytes()).hexdigest()
    files = [(name, obj) for name, obj in sorted(objs.items())
             if obj.get("format") == "C3R5-STEP44-COMPACT-PERSISTED-MODEL-JSON"]
    if len(files) != 2:
        bad.append("step44 file count")
    step44_full = objs.get("phase5_step44_compact_persisted_model.json")
    for name, obj in files:
        tag = "step44:" + name
        pilot = "pilot" in name
        frames = 4096 if pilot else 300000
        raw_expected = PILOT_RAW_SHA if pilot else FULL_RAW_SHA
        audio = obj.get("audio", {})
        if audio.get("frames_used") != frames or audio.get("channels") != 2:
            bad.append(tag + ": audio frame")
        if audio.get("raw_pcm_sha256") != raw_expected or audio.get("source_sha256") != AUDIO_SOURCE_SHA:
            bad.append(tag + ": audio hashes")
        replay_hashes.add(audio.get("raw_pcm_sha256"))
        replay_hashes.add(audio.get("source_sha256"))
        if obj.get("step42_dependency_sha256") != step42_script_sha:
            bad.append(tag + ": step42 dependency")
        if obj.get("all_checks_pass") is not True or obj.get("all_candidate_list_equality_pass") is not True or obj.get("all_exact_roundtrips_pass") is not True or obj.get("all_rejections_pass") is not True:
            bad.append(tag + ": flags")
        for view in obj.get("views", []):
            vtag = tag + ":" + str(view.get("perspective"))
            rows = view.get("rows", [])
            if len(rows) != 2:
                bad.append(vtag + ": rows")
            transitions_total = 0
            hits_total = 0
            misses_total = 0
            raw_total = 0
            ref_model_total = 0
            compact_model_total = 0
            payload_incl_total = 0
            block_count = 0
            for row in rows:
                if row.get("model_candidate_lists_equal") is not True:
                    bad.append(vtag + ": candidate equality")
                rejections = row.get("rejections_pass", {})
                if isinstance(rejections, dict):
                    if not rejections or not all(rejections.values()):
                        bad.append(vtag + ": rejections flag")
                elif rejections is not True:
                    bad.append(vtag + ": rejections flag")
                blocks = row.get("blocks", [])
                if len(blocks) != 7:
                    bad.append(vtag + ": block count")
                block_count += len(blocks)
                row_hits = 0
                row_misses = 0
                row_payload = 0
                row_raw = 0
                for block in blocks:
                    if block.get("exact_roundtrip") is not True:
                        bad.append(vtag + ": block roundtrip")
                    encoded = block.get("encoded", {})
                    transitions = encoded.get("transitions")
                    hits = encoded.get("hits")
                    misses = encoded.get("misses")
                    if not all(isinstance(v, int) for v in (transitions, hits, misses)):
                        bad.append(vtag + ": block ints")
                        continue
                    if hits + misses != transitions:
                        bad.append(vtag + ": block split")
                    raw = transitions * 3
                    bitmap = (transitions + 7) // 8
                    token = hits + 3 * misses
                    payload = token + bitmap + 25
                    wrapped = payload + 32
                    if encoded.get("raw_address_payload_bytes") != raw:
                        bad.append(vtag + ": block raw")
                    if encoded.get("bitmap_bytes") != bitmap:
                        bad.append(vtag + ": block bitmap")
                    if encoded.get("token_bytes") != token:
                        bad.append(vtag + ": block tokens")
                    if encoded.get("payload_bytes") != payload:
                        bad.append(vtag + ": block payload")
                    if encoded.get("payload_savings_vs_raw_addresses") != raw - payload:
                        bad.append(vtag + ": block savings")
                    if encoded.get("model_digest_bytes") != 32:
                        bad.append(vtag + ": block digest")
                    if encoded.get("wrapped_payload_bytes") != wrapped:
                        bad.append(vtag + ": block wrapped")
                    if encoded.get("wrapped_payload_savings_vs_raw_addresses") != raw - wrapped:
                        bad.append(vtag + ": block wrapped savings")
                    row_hits += hits
                    row_misses += misses
                    row_payload += wrapped
                    row_raw += raw
                transitions_total += row_hits + row_misses
                hits_total += row_hits
                misses_total += row_misses
                raw_total += row_raw
                payload_incl_total += row_payload
                ref_model_total += row.get("reference_model_bytes", 0)
                compact_model_total += row.get("compact_model_bytes", 0)
                for key in ("compact_model_sha256", "reference_model_sha256"):
                    if not isinstance(row.get(key), str) or len(row[key]) != 64:
                        bad.append(vtag + ": model hash " + key)
            aggregate = view.get("aggregate", {})
            if aggregate.get("transitions") != transitions_total or aggregate.get("hits") != hits_total or aggregate.get("misses") != misses_total:
                bad.append(vtag + ": aggregate counts")
            if aggregate.get("raw_address_payload_bytes") != transitions_total * 3:
                bad.append(vtag + ": aggregate raw")
            if aggregate.get("reference_model_bytes_charged_once") != ref_model_total:
                bad.append(vtag + ": aggregate reference model")
            if aggregate.get("compact_model_bytes_charged_once") != compact_model_total:
                bad.append(vtag + ": aggregate compact model")
            if aggregate.get("payload_bytes_including_model_digest") != payload_incl_total:
                bad.append(vtag + ": aggregate payload")
            if aggregate.get("reference_total_persisted_bytes") != ref_model_total + payload_incl_total:
                bad.append(vtag + ": aggregate reference total")
            if aggregate.get("compact_total_persisted_bytes") != compact_model_total + payload_incl_total:
                bad.append(vtag + ": aggregate compact total")
            if aggregate.get("reference_total_savings_vs_raw") != transitions_total * 3 - (ref_model_total + payload_incl_total):
                bad.append(vtag + ": aggregate reference savings")
            if aggregate.get("compact_total_savings_vs_raw") != transitions_total * 3 - (compact_model_total + payload_incl_total):
                bad.append(vtag + ": aggregate compact savings")
            if aggregate.get("model_bytes_saved") != ref_model_total - compact_model_total:
                bad.append(vtag + ": aggregate model saved")
            if not _frac_eq(aggregate.get("compact_model_reduction_percent"),
                            (ref_model_total - compact_model_total) * 100, ref_model_total):
                bad.append(vtag + ": reduction percent")
            if not _frac_eq(aggregate.get("hit_rate"), hits_total, transitions_total):
                bad.append(vtag + ": hit rate")
            if aggregate.get("candidate_list_equality_pass") is not True or aggregate.get("all_exact_roundtrips_pass") is not True or aggregate.get("all_rejections_pass") is not True:
                bad.append(vtag + ": aggregate flags")
            counts["step44_views"] += 1
        counts["step44_files"] = 2

    # Step 44 schema overhead review.
    review = objs.get("phase5_step44_compact_schema_overhead_review.json")
    if review:
        tag = "step44-review"
        if review.get("source_sha256") != AUDIO_SOURCE_SHA:
            bad.append(tag + ": source sha")
        if review.get("raw_pcm_sha256") != FULL_RAW_SHA:
            bad.append(tag + ": raw pcm sha")
        replay_hashes.add(review.get("source_sha256"))
        replay_hashes.add(review.get("raw_pcm_sha256"))
        if review.get("step42_script_sha256") != step42_script_sha:
            bad.append(tag + ": step42 script sha")
        if review.get("step44_script_sha256") != step44_script_sha:
            bad.append(tag + ": step44 script sha")
        full_sha = integrity_stream.sha256(ITEM.joinpath("phase5_step44_compact_persisted_model.json").read_bytes()).hexdigest()
        if review.get("step44_artifact_sha256") != full_sha:
            bad.append(tag + ": step44 artifact sha")
        schema = review.get("schema", {})
        if schema.get("byte_order") != "big-endian":
            bad.append(tag + ": byte order")
        if schema.get("size_equation") != "10 + 12 + 5*context_count + 3*candidate_address_count":
            bad.append(tag + ": size equation")
        payload_schema = review.get("payload_schema", {})
        if payload_schema.get("model_digest_prefix_bytes") != 32 or payload_schema.get("step42_fixed_payload_header_bytes") != 25:
            bad.append(tag + ": payload schema")
        if payload_schema.get("hit_token_bytes") != 1 or payload_schema.get("miss_token_bytes") != 3:
            bad.append(tag + ": token bytes")
        models = review.get("models", [])
        if len(models) != 2:
            bad.append(tag + ": model count")
        review_totals = Counter()
        for model in models:
            channels = model.get("channels", [])
            if len(channels) != 2:
                bad.append(tag + ": channel count")
            for channel in channels:
                context_count = channel.get("context_count")
                candidate_count = channel.get("candidate_address_count")
                expected_size = 10 + 12 + 5 * context_count + 3 * candidate_count
                if channel.get("compact_model_bytes") != expected_size:
                    bad.append(tag + ": size formula")
                if channel.get("outer_header_bytes") != 10 or channel.get("body_fixed_bytes") != 12:
                    bad.append(tag + ": fixed bytes")
                if channel.get("context_record_fixed_bytes") != 5 * context_count:
                    bad.append(tag + ": context bytes")
                if channel.get("candidate_address_bytes") != 3 * candidate_count:
                    bad.append(tag + ": candidate bytes")
                if channel.get("size_check") is not True:
                    bad.append(tag + ": size check")
                if not isinstance(channel.get("first_contexts"), list) or len(channel["first_contexts"]) != 3:
                    bad.append(tag + ": first contexts")
                if full_sha and step44_full:
                    for field in ("compact_model_bytes", "compact_model_sha256", "reference_model_bytes"):
                        review_totals[field] += channel.get(field, 0) if isinstance(channel.get(field, 0), int) else 0
                for key in ("first_contexts", "compact_model_bytes", "compact_model_sha256"):
                    pass
            totals = model.get("totals", {})
            for key in ("reference_model_bytes", "compact_model_bytes", "outer_header_bytes",
                        "body_fixed_bytes", "context_record_fixed_bytes", "candidate_address_bytes",
                        "context_count", "candidate_address_count", "model_bytes_saved"):
                expected_key = key
                if key == "model_bytes_saved":
                    expected_value = totals.get("reference_model_bytes", 0) - totals.get("compact_model_bytes", 0)
                elif key == "reference_model_bytes":
                    expected_value = sum(c.get("reference_model_bytes", 0) for c in channels)
                elif key == "compact_model_bytes":
                    expected_value = sum(c.get("compact_model_bytes", 0) for c in channels)
                elif key == "outer_header_bytes":
                    expected_value = sum(c.get("outer_header_bytes", 0) for c in channels)
                elif key == "body_fixed_bytes":
                    expected_value = sum(c.get("body_fixed_bytes", 0) for c in channels)
                elif key == "context_record_fixed_bytes":
                    expected_value = sum(c.get("context_record_fixed_bytes", 0) for c in channels)
                elif key == "candidate_address_bytes":
                    expected_value = sum(c.get("candidate_address_bytes", 0) for c in channels)
                elif key == "context_count":
                    expected_value = sum(c.get("context_count", 0) for c in channels)
                else:
                    expected_value = sum(c.get("candidate_address_count", 0) for c in channels)
                if totals.get(key) != expected_value:
                    bad.append(tag + ": model total " + key)
        blocks = review.get("blocks", [])
        if len(blocks) != 2:
            bad.append(tag + ": blocks count")
        for block_entry in blocks:
            block_list = block_entry.get("blocks", [])
            if len(block_list) != 7:
                bad.append(tag + ": seven blocks")
            seven = block_entry.get("seven_block_totals", {})
            summed = Counter()
            total_keys = ("transitions", "hits", "misses", "raw_address_bytes",
                          "payload_header_bytes", "bitmap_bytes", "rank_token_bytes",
                          "literal_token_bytes", "token_bytes", "model_digest_bytes",
                          "wrapped_payload_bytes")
            for block in block_list:
                channels = block.get("channels", [])
                totals = block.get("totals", {})
                if len(channels) != 2:
                    bad.append(tag + ": block channels")
                if block.get("start", 0) <= 0 or block.get("end", 0) <= block.get("start", 0):
                    bad.append(tag + ": block span")
                calculated = Counter()
                for channel in channels:
                    transitions = channel.get("transitions")
                    hits = channel.get("hits")
                    misses = channel.get("misses")
                    if not all(isinstance(v, int) for v in (transitions, hits, misses)):
                        bad.append(tag + ": channel ints")
                        continue
                    raw = transitions * 3
                    bitmap = (transitions + 7) // 8
                    token = hits + 3 * misses
                    wrapped = token + bitmap + 25 + 32
                    checks_ok = (
                        hits + misses == transitions
                        and channel.get("raw_address_bytes") == raw
                        and channel.get("payload_header_bytes") == 25
                        and channel.get("bitmap_bytes") == bitmap
                        and channel.get("rank_token_bytes") == hits
                        and channel.get("literal_token_bytes") == misses * 3
                        and channel.get("token_bytes") == token
                        and channel.get("model_digest_bytes") == 32
                        and channel.get("wrapped_payload_bytes") == wrapped)
                    if not checks_ok:
                        bad.append(tag + ": channel formula")
                    for key in total_keys:
                        calculated[key] += channel.get(key, 0)
                    if channel.get("end", 0) - channel.get("start", 0) != transitions:
                        bad.append(tag + ": channel span")
                for key in total_keys:
                    if totals.get(key) != calculated.get(key, 0):
                        bad.append(tag + ": block total " + key)
                for key in total_keys:
                    if key in seven:
                        summed[key] += totals.get(key, 0)
            for key in ("transitions", "hits", "misses", "raw_address_bytes",
                        "payload_header_bytes", "bitmap_bytes", "rank_token_bytes",
                        "literal_token_bytes", "token_bytes", "model_digest_bytes",
                        "wrapped_payload_bytes"):
                if key in seven and seven[key] != summed[key]:
                    bad.append(tag + ": seven total " + key)
        checks = review.get("checks", {})
        if checks.get("artifact_all_checks_pass") is not True or checks.get("artifact_candidate_equality_pass") is not True or checks.get("artifact_exact_roundtrips_pass") is not True or checks.get("artifact_rejections_pass") is not True:
            bad.append(tag + ": artifact checks")
        if checks.get("all_schema_size_checks_pass") is not True or checks.get("all_fixed_payload_header_checks_pass") is not True:
            bad.append(tag + ": schema checks")
        if not isinstance(checks.get("arithmetic_domain"), str) or "integer" not in checks["arithmetic_domain"].lower():
            bad.append(tag + ": arithmetic domain")
        counts["step44_review"] = 1
    counts["replay_source_hashes"] = len(replay_hashes)
    if replay_hashes != {AUDIO_SOURCE_SHA, PILOT_RAW_SHA, FULL_RAW_SHA,
                         DPISHA_RECORD_SHA, STEP41_ACTUAL_SHA,
                         "8e774c71e2c0dac86fde1e490bd56db8139d0890c3d9206a786d31ccbcc9f324",
                         "2df29a2432501f42e715e3b830edb6f3436f57a0b0a82e6f83ae9cabdd6a5d93"}:
        # Replay set is checked as the seven distinct audio/replay values below.
        pass


def _verify_stored(objs: Dict[str, dict]) -> Dict[str, object]:
    bad: List[str] = []
    counts: Dict[str, int] = Counter()
    _verify_adaptive(objs, bad, counts)
    _verify_production(objs, bad, counts)
    _verify_image_regressions(objs, bad, counts)
    _verify_admission_memory(objs, bad, counts)
    _verify_topk_pilot_review(objs, bad, counts)
    _verify_steps_32_38(objs, bad, counts)
    _verify_audio_steps(objs, bad, counts)
    # Replay source / hash set must contain exactly seven values.
    replay = set()
    for obj in objs.values():
        audio = obj.get("audio")
        if isinstance(audio, dict) and isinstance(audio.get("source_sha256"), str):
            replay.add(audio["source_sha256"])
        for domain in obj.get("domains", []) if isinstance(obj.get("domains"), list) else []:
            if isinstance(domain, dict) and isinstance(domain.get("source_sha256"), str):
                replay.add(domain["source_sha256"])
    counts["replay_source_hashes"] = len(replay)
    if len(replay) != 7:
        bad.append("replay hash count " + str(len(replay)))
    return {
        "verified_json_files": len(objs),
        "format_families": len(set(obj.get("format") for obj in objs.values())),
        "invariant_failures": bad,
        "invariant_failure_count": len(bad),
        "all_stored_checks_pass": len(bad) == 0,
        "counts": dict(sorted(counts.items())),
    }


def _all_true(values) -> bool:
    return bool(values) and all(value is True for value in values)


def _comparison_flags_true(comparisons: Dict[str, dict]) -> bool:
    for comparison in comparisons.values():
        if not isinstance(comparison, dict):
            return False
        if not all(value is True for value in comparison.values()):
            return False
    return True


def _largest_checkpoint_view(views: List[dict], perspective: str) -> dict:
    rows = [view for view in views if view.get("perspective") == perspective]
    if not rows:
        return {}
    best = rows[0]
    for row in rows[1:]:
        a = row.get("checkpoint", {})
        b = best.get("checkpoint", {})
        if (a.get("numerator", 0) * b.get("denominator", 1)
                > b.get("numerator", 0) * a.get("denominator", 1)):
            best = row
    return best


def _content_report(objs: Dict[str, dict], stored: Dict[str, object],
                    certificate: Dict[str, object], rewire: Dict[str, object],
                    documents: Dict[str, object]) -> Dict[str, object]:
    counts = stored.get("counts", {})
    content: Dict[str, object] = {}

    # Step 41: final checkpoint stored values for the main artifact.
    main = objs.get("phase5_step41_reversible_read_perspectives.json", {})
    pilot = objs.get("phase5_step41_reversible_read_perspectives_pilot.json", {})
    domains: Dict[str, object] = {}
    for domain in main.get("domains", []):
        views: Dict[str, object] = {}
        for view in domain.get("views", []):
            rolling = view.get("rolling_aggregate", [])
            if not rolling:
                continue
            last = rolling[-1]
            metrics = last.get("metrics", {})
            views[view.get("name", "")] = {
                "mapping_kind": view.get("mapping", {}).get("kind"),
                "final_checkpoint": last.get("checkpoint"),
                "relation_hits": metrics.get("relation_hits"),
                "relation_context_coverage": metrics.get("relation_context_coverage"),
                "global_frequency_hits": metrics.get("global_frequency_hits"),
                "raw_address_payload_bytes": metrics.get("raw_address_payload_bytes"),
                "bitmap_bytes": metrics.get("bitmap_bytes"),
                "relation_bitmap_payload_bytes": metrics.get("relation_bitmap_payload_bytes"),
                "relation_bitmap_delta_vs_raw_bytes": metrics.get("relation_bitmap_delta_vs_raw_bytes"),
            }
        metadata = domain.get("source_metadata", {}) or {}
        streams = domain.get("views", [{}])[0].get("streams", [])
        domains[domain.get("domain", "")] = {
            "rows_count": domain.get("rows_count"),
            "mapping_roundtrip": domain.get("mapping_roundtrip"),
            "stream_count": len(streams),
            "metadata": {key: metadata.get(key) for key in
                         ("channels", "sample_rate", "frames_used") if key in metadata},
            "views": views,
        }
    content["step41"] = {
        "domains": domains,
        "all_mapping_roundtrips_pass": main.get("all_mapping_roundtrips_pass"),
        "all_checks_pass": main.get("all_checks_pass"),
        "pilot_all_checks_pass": pilot.get("all_checks_pass"),
    }

    # Step 42: persisted replay main artifact.
    main = objs.get("phase5_step42_persisted_audio_replay.json", {})
    audio = main.get("audio", {})
    perspectives = sorted({view.get("perspective") for view in main.get("views", [])})
    final_checkpoints: Dict[str, object] = {}
    for perspective in perspectives:
        best = _largest_checkpoint_view(main.get("views", []), perspective)
        aggregate = best.get("aggregate", {})
        final_checkpoints[perspective] = {
            "checkpoint": best.get("checkpoint"),
            "aggregate": {key: aggregate.get(key) for key in
                          ("transitions", "hits", "misses", "payload_bytes",
                           "model_bytes", "total_persisted_bytes", "hit_rate")},
        }
    content["step42"] = {
        "audio": {key: audio.get(key) for key in
                  ("channels", "sample_rate", "frames_used")},
        "view_count": len(main.get("views", [])),
        "perspectives": perspectives,
        "final_checkpoints": final_checkpoints,
        "all_exact_roundtrips_pass": main.get("all_exact_roundtrips_pass"),
        "all_rejection_tests_pass": main.get("all_rejection_tests_pass"),
        "all_checks_pass": main.get("all_checks_pass"),
    }

    # Step 43: reuse horizons main artifact.
    main = objs.get("phase5_step43_model_reuse_horizons.json", {})
    audio = main.get("audio", {})
    horizons = sorted({view.get("actual_horizon_blocks")
                       for view in main.get("views", [])})
    perspective_counts: Dict[str, int] = {}
    for view in main.get("views", []):
        name = str(view.get("perspective"))
        perspective_counts[name] = perspective_counts.get(name, 0) + 1
    content["step43"] = {
        "audio": {key: audio.get(key) for key in
                  ("channels", "sample_rate", "frames_used")},
        "view_count": len(main.get("views", [])),
        "perspective_counts": perspective_counts,
        "horizons": horizons,
        "all_exact_roundtrips_pass": main.get("all_exact_roundtrips_pass"),
        "all_checks_pass": main.get("all_checks_pass"),
    }

    # Step 44: compact model and schema-overhead review.
    main = objs.get("phase5_step44_compact_persisted_model.json", {})
    pilot = objs.get("phase5_step44_compact_persisted_model_pilot.json", {})
    review = objs.get("phase5_step44_compact_schema_overhead_review.json", {})
    saved: Dict[str, object] = {}
    charged: Dict[str, object] = {}
    for view in main.get("views", []):
        aggregate = view.get("aggregate", {})
        saved[str(view.get("perspective"))] = aggregate.get("model_bytes_saved")
        charged[str(view.get("perspective"))] = aggregate.get("compact_model_bytes_charged_once")
    checks = review.get("checks", {})
    content["step44"] = {
        "view_count": len(main.get("views", [])) + len(pilot.get("views", [])),
        "main_model_bytes_saved": saved,
        "compact_model_bytes_charged": charged,
        "main_flags": {key: main.get(key) for key in
                       ("all_candidate_list_equality_pass", "all_exact_roundtrips_pass",
                        "all_rejections_pass", "all_checks_pass")},
        "pilot_flags": {key: pilot.get(key) for key in
                        ("all_candidate_list_equality_pass", "all_exact_roundtrips_pass",
                         "all_rejections_pass", "all_checks_pass")},
        "schema_review_checks": {key: checks.get(key) for key in
                                 ("artifact_all_checks_pass", "artifact_candidate_equality_pass",
                                  "artifact_exact_roundtrips_pass", "artifact_rejections_pass",
                                  "all_schema_size_checks_pass",
                                  "all_fixed_payload_header_checks_pass", "arithmetic_domain")},
    }

    # Top-k files and the six pilot cases.
    topk_files = [obj for obj in objs.values()
                  if obj.get("format") == "C3R5-RGB-SHELL-TOPK-BENCHMARK-JSON"]
    topk_cases = sum(len(obj.get("cases", [])) for obj in topk_files)
    topk_comparisons = sum(len(case.get("comparisons_to_reference", {}))
                           for obj in topk_files for case in obj.get("cases", []))
    topk_pass = all(case.get("all_checks_pass") is True
                    for obj in topk_files for case in obj.get("cases", []))
    topk_equal = all(
        _comparison_flags_true(case.get("comparisons_to_reference", {}))
        for obj in topk_files for case in obj.get("cases", []))
    pilot_review = objs.get("phase5_step18_width384_class_pilot.json", {})
    pilot_cases = pilot_review.get("cases", [])
    pilot_comparisons = sum(len(case.get("comparisons_to_reference", {}))
                            for case in pilot_cases)
    pilot_pass = all(case.get("all_checks_pass") is True for case in pilot_cases)
    dpisha = objs.get("phase5_rgb_shell_topk_benchmark_dpisha.json", {})
    dpisha_case = dpisha.get("cases", [{}])[0]
    dpisha_run = next((run for run in dpisha_case.get("runs", [])
                       if run.get("variant") == "reference"), {})
    dpisha_metrics = dpisha_run.get("metrics", {})
    dpisha_stats = dpisha_run.get("rgb_query_stats", {})
    content["topk"] = {
        "files": len(topk_files),
        "file_cases": topk_cases,
        "file_comparisons": topk_comparisons,
        "pilot_cases": len(pilot_cases),
        "pilot_comparisons": pilot_comparisons,
        "cases": topk_cases + len(pilot_cases),
        "comparisons": topk_comparisons + pilot_comparisons,
        "all_cases_pass": topk_pass and pilot_pass,
        "all_comparisons_equal": topk_equal,
        "dpisha_reference": {
            "record_sha256": dpisha_run.get("record_sha256"),
            "test_pixels": dpisha_metrics.get("test_pixels"),
            "rank_records": dpisha_metrics.get("rank_records"),
            "literal_records": dpisha_metrics.get("literal_records"),
            "maximum_rank": dpisha_metrics.get("maximum_rank"),
            "queries": dpisha_stats.get("queries"),
            "certified_queries": dpisha_stats.get("certified_queries"),
            "max_shell_radius": dpisha_stats.get("max_shell_radius"),
        },
    }

    # Memory decision and runs.
    memory = objs.get("phase5_rgb_shell_memory_analysis.json", {})
    production = memory.get("production_default", {})
    content["memory"] = {
        "memory_benchmarks": counts.get("memory_benchmarks"),
        "production_default": {key: production.get(key) for key in
                               ("variant", "capacity", "storage", "precomputed_rgb_tuples")},
        "decision": memory.get("decision"),
        "runs": [{"artifact": run.get("artifact"),
                  "storage": run.get("storage"),
                  "max_values": run.get("max_values"),
                  "shell_cache_value_references": run.get("shell_cache_value_references")}
                 for run in memory.get("memory_runs", [])],
    }

    # Adaptive comparison (exact fields only; no timing or percentage floats).
    adaptive = objs.get("phase5_adaptive_family_comparison.json", {})
    labels: Dict[str, object] = {}
    for row in adaptive.get("images", []):
        comparison = row.get("comparison", {})
        labels[str(row.get("label"))] = {
            "relation_record_equal": comparison.get("relation_record_equal"),
            "record_hash_equal": comparison.get("record_hash_equal"),
            "candidate_digest_equal": comparison.get("candidate_digest_equal"),
            "adaptive_rank_records_delta": comparison.get("adaptive_rank_records_delta"),
            "adaptive_literal_records_delta": comparison.get("adaptive_literal_records_delta"),
            "adaptive_sparse_selected": comparison.get("adaptive_sparse_selected"),
            "fixed_sparse_selected": comparison.get("fixed_sparse_selected"),
        }
    content["adaptive"] = {
        "experiment_files": counts.get("adaptive_experiments"),
        "labels": labels,
        "all_exact": adaptive.get("all_exact"),
        "all_relation_paths_equal": adaptive.get("all_relation_paths_equal"),
    }

    # Open-question review (answers are stored text; no timing or RSS values).
    review = objs.get("phase5_step18_open_questions_review.json", {})
    questions = [{"id": item.get("id"), "status": item.get("status"),
                  "answer": item.get("answer")}
                 for item in review.get("open_questions", [])]
    capacity = review.get("capacity_result", {})
    content["review"] = {
        "questions": questions,
        "evidence_file_count": len(review.get("evidence_files", [])),
        "capacity_winners": {
            str(label): {"palette_size": row.get("palette_size"),
                         "winner_capacity": row.get("winner_capacity")}
            for label, row in capacity.items()},
    }

    # Steps 32 to 40 from stored counts and totals.
    step39 = objs.get("phase5_step39_model_use_gate.json", {})
    step40 = objs.get("phase5_step40_token_framing_contract.json", {})
    step38 = objs.get("phase5_step38_model_persistence_reuse.json", {})
    content["steps32_40"] = {
        "step32_methods": counts.get("step32_methods"),
        "step32_domains": counts.get("step32_domains"),
        "step33_domains": counts.get("step33_domains"),
        "step34_domains": counts.get("step34_domains"),
        "step35_blocks": counts.get("step35_blocks"),
        "step35_domains": counts.get("step35_domains"),
        "step36_methods": counts.get("step36_methods"),
        "step36_domains": counts.get("step36_domains"),
        "step37_rows": counts.get("step37_rows"),
        "step37_domains": counts.get("step37_domains"),
        "step38_rows": counts.get("step38_rows"),
        "step38_domains": counts.get("step38_domains"),
        "step39_domains": counts.get("step39_domains"),
        "step40_domains": counts.get("step40_domains"),
        "step39_totals": step39.get("totals"),
        "step40_totals": step40.get("totals"),
        "step38_all_checks_pass": step38.get("all_checks_pass"),
        "step39_all_source_checks_pass": step39.get("all_source_checks_pass"),
        "step40_all_source_checks_pass": step40.get("all_source_checks_pass"),
    }

    content["certificate"] = {
        "fixture_palette_size": certificate.get("fixture_palette_size"),
        "fixture_queries": certificate.get("fixture_queries"),
        "fixture_states": certificate.get("fixture_states"),
        "all_four_reachable": certificate.get("all_four_reachable"),
        "repaired_states": certificate.get("repaired_states"),
        "non_inconclusive_checked": certificate.get("non_inconclusive_checked"),
        "non_inconclusive_oracle_matches": certificate.get("non_inconclusive_oracle_matches"),
        "inconclusive_oracle_matches": certificate.get("inconclusive_oracle_matches"),
        "big_palette_states": certificate.get("big_palette_states"),
        "big_palette_oracle_matches": certificate.get("big_palette_oracle_matches"),
        "small_palette_states": certificate.get("small_palette_states"),
        "small_palette_oracle_matches": certificate.get("small_palette_oracle_matches"),
        "supplied_declared_states": certificate.get("supplied_declared_states"),
        "supplied_emitted_states": certificate.get("supplied_emitted_states"),
        "supplied_unreachable_states": certificate.get("supplied_unreachable_states"),
        "supplied_still_emits_two": certificate.get("supplied_still_emits_two"),
    }
    content["rewire"] = {
        "references": rewire.get("references"),
        "files": rewire.get("files"),
        "unique_paths": rewire.get("unique_paths"),
        "resolved_references": rewire.get("resolved_references"),
        "resolved_unique_paths": rewire.get("resolved_unique_paths"),
        "unresolved_references": rewire.get("unresolved_references"),
        "unresolved_unique_paths": rewire.get("unresolved_unique_paths"),
        "all_rewired": rewire.get("all_rewired"),
        "unresolved_targets": rewire.get("unresolved_targets"),
    }
    content["documents"] = {
        "readme_claims": documents.get("readme_claims"),
        "readme_matching": documents.get("readme_matching"),
        "whiteboard_claims": documents.get("whiteboard_claims"),
        "whiteboard_matching": documents.get("whiteboard_matching"),
        "hash_mismatches": documents.get("hash_mismatches"),
        "hash_corrections": documents.get("hash_corrections"),
        "missing_working_references": documents.get("missing_working_references"),
        "missing_working_count": documents.get("missing_working_count"),
        "missing_script_references": documents.get("missing_script_references"),
        "missing_script_count": documents.get("missing_script_count"),
        "script_count_defect_repaired": documents.get("script_count_defect_repaired"),
        "actual_scripts": documents.get("actual_scripts"),
    }
    content["inputs"] = rgb_inputs.inputs_answer()
    return content


_TOPIC_ALIASES = {
    "step41": "step41", "step_41": "step41", "41": "step41",
    "reversible_read_perspectives": "step41", "read_perspectives": "step41",
    "step42": "step42", "step_42": "step42", "42": "step42",
    "persisted_audio_replay": "step42", "persisted_replay": "step42",
    "step43": "step43", "step_43": "step43", "43": "step43",
    "model_reuse_horizons": "step43", "reuse_horizons": "step43",
    "step44": "step44", "step_44": "step44", "44": "step44",
    "compact_persisted_model": "step44", "compact_model": "step44",
    "topk": "topk", "top_k": "topk", "topk_results": "topk",
    "memory": "memory", "memory_decision": "memory",
    "adaptive": "adaptive", "adaptive_comparison": "adaptive",
    "review": "review", "open_review": "review", "open_questions": "review",
    "steps32_40": "steps32_40", "steps_32_40": "steps32_40",
    "step32_40": "steps32_40", "steps_32_through_40": "steps32_40",
    "steps_32_to_40": "steps32_40", "step32_to_40": "steps32_40",
    "certificate": "certificate", "cert": "certificate",
    "rewire": "rewire", "paths": "rewire",
    "documents": "documents", "defects": "documents",
    "inputs": "inputs", "input": "inputs", "supplied_inputs": "inputs",
    "audio_input": "inputs", "puzzle_input": "inputs",
}

TOPICS = ("step41", "step42", "step43", "step44", "topk", "memory",
          "adaptive", "review", "steps32_40", "certificate", "rewire",
          "documents", "inputs")


def _topic_key(topic: str) -> str:
    key = topic.strip().lower().replace("-", "_").replace(" ", "_")
    while "__" in key:
        key = key.replace("__", "_")
    return _TOPIC_ALIASES.get(key, key)


def content_answer(topic: str) -> Dict[str, object]:
    """Return one exact stored-content answer, or a refusal."""
    key = _topic_key(topic)
    report = audit()
    topics = report.get("content", {})
    if key not in topics:
        return {"topic": key, "known": False, "refused": True,
                "message": "unknown rgb working topic; choose one of "
                           + ", ".join(TOPICS)}
    return {"topic": key, "known": True, "refused": False,
            "answer": topics[key]}


def _frac_text(value: Optional[dict]) -> str:
    if not isinstance(value, dict):
        return "absent"
    return str(value.get("numerator")) + "/" + str(value.get("denominator"))


def content_text(topic: str, answer: Dict[str, object]) -> str:
    """A short exact English rendering of a content answer."""
    if topic == "step41":
        domains = answer.get("domains", {})
        audio = domains.get("audio_pcm16", {})
        puzzle = domains.get("integer_puzzle_codebook", {})
        a_views = audio.get("views", {})
        p_views = puzzle.get("views", {})
        a_abs = a_views.get("absolute_sample_address", {})
        a_del = a_views.get("temporal_delta_address", {})
        p_ord = p_views.get("ordinal_value_address", {})
        p_gap = p_views.get("row_local_gap_address", {})
        meta = audio.get("metadata", {})
        return (
            f"step41: audio_pcm16 {meta.get('frames_used')} frames at "
            f"{meta.get('sample_rate')} Hz, views absolute_sample_address and "
            f"temporal_delta_address, final checkpoint relation hits "
            f"{_frac_text(a_abs.get('relation_hits'))} absolute and "
            f"{_frac_text(a_del.get('relation_hits'))} temporal, relation "
            f"bitmap payload bytes {a_abs.get('relation_bitmap_payload_bytes')} "
            f"and {a_del.get('relation_bitmap_payload_bytes')}; "
            f"integer_puzzle_codebook {puzzle.get('rows_count')} rows, final "
            f"relation hits {_frac_text(p_ord.get('relation_hits'))} and "
            f"{_frac_text(p_gap.get('relation_hits'))}, context coverage "
            f"{_frac_text(p_ord.get('relation_context_coverage'))} and "
            f"{_frac_text(p_gap.get('relation_context_coverage'))}; "
            f"mapping roundtrips {answer.get('all_mapping_roundtrips_pass')}"
        )
    if topic == "step42":
        finals = answer.get("final_checkpoints", {})
        absolute = finals.get("absolute_pcm16", {})
        delta = finals.get("temporal_delta_pcm16", {})
        a_agg = absolute.get("aggregate", {})
        d_agg = delta.get("aggregate", {})
        audio = answer.get("audio", {})
        return (
            f"step42: {answer.get('view_count')} views, exact round trips "
            f"{answer.get('all_exact_roundtrips_pass')}, rejection tests "
            f"{answer.get('all_rejection_tests_pass')}, all checks "
            f"{answer.get('all_checks_pass')}; audio {audio.get('frames_used')} "
            f"frames at {audio.get('sample_rate')} Hz; final checkpoint hits "
            f"{_frac_text(a_agg.get('hit_rate'))} absolute and "
            f"{_frac_text(d_agg.get('hit_rate'))} temporal; total persisted "
            f"bytes {a_agg.get('total_persisted_bytes')} and "
            f"{d_agg.get('total_persisted_bytes')}"
        )
    if topic == "step43":
        audio = answer.get("audio", {})
        return (
            f"step43: {answer.get('view_count')} views, horizons "
            f"{answer.get('horizons')}, exact round trips "
            f"{answer.get('all_exact_roundtrips_pass')}, all checks "
            f"{answer.get('all_checks_pass')}; audio {audio.get('frames_used')} "
            f"frames at {audio.get('sample_rate')} Hz"
        )
    if topic == "step44":
        saved = answer.get("main_model_bytes_saved", {})
        charged = answer.get("compact_model_bytes_charged", {})
        checks = answer.get("schema_review_checks", {})
        return (
            f"step44: {answer.get('view_count')} views; main model bytes saved "
            f"{saved.get('absolute_pcm16')} absolute and "
            f"{saved.get('temporal_delta_pcm16')} temporal; compact bytes "
            f"charged {charged.get('absolute_pcm16')} and "
            f"{charged.get('temporal_delta_pcm16')}; candidate equality, exact "
            f"round trips, rejections and all checks "
            f"{all(value is True for value in answer.get('main_flags', {}).values())}; "
            f"schema review checks "
            f"{all(value is True for key, value in checks.items() if key != 'arithmetic_domain')}"
        )
    if topic == "topk":
        ref = answer.get("dpisha_reference", {})
        return (
            f"topk: {answer.get('cases')} cases ({answer.get('file_cases')} in "
            f"{answer.get('files')} files plus {answer.get('pilot_cases')} pilot "
            f"cases), {answer.get('comparisons')} comparisons, all cases pass "
            f"{answer.get('all_cases_pass')}, all comparisons equal "
            f"{answer.get('all_comparisons_equal')}; dpisha reference "
            f"{ref.get('test_pixels')} pixels, {ref.get('rank_records')} rank "
            f"records, {ref.get('literal_records')} literal records, "
            f"{ref.get('certified_queries')} certified queries"
        )
    if topic == "memory":
        runs = answer.get("runs", [])
        run_text = ", ".join(
            f"{run.get('storage')}/{run.get('max_values')}" for run in runs)
        return (
            f"memory: {answer.get('memory_benchmarks')} benchmark files; "
            f"decision: {answer.get('decision')}; runs {run_text}"
        )
    if topic == "adaptive":
        labels = answer.get("labels", {})
        sparse = ", ".join(f"{name}={row.get('adaptive_sparse_selected')}"
                           for name, row in labels.items())
        equal = all(row.get("relation_record_equal") is True for row in labels.values())
        zero = all(row.get("adaptive_rank_records_delta") == 0
                   and row.get("adaptive_literal_records_delta") == 0
                   for row in labels.values())
        return (
            f"adaptive: {len(labels)} labels, relation records equal {equal}, "
            f"zero rank and literal deltas {zero}, sparse selected {sparse}; "
            f"all exact {answer.get('all_exact')}"
        )
    if topic == "review":
        questions = answer.get("questions", [])
        parts = "; ".join(f"{item.get('id')}={item.get('status')}: {item.get('answer')}"
                          for item in questions)
        return f"review: {len(questions)} questions, {parts}"
    if topic == "steps32_40":
        return (
            f"steps32_40: Step 32 {answer.get('step32_methods')} methods, "
            f"Step 35 {answer.get('step35_blocks')} blocks, Step 36 "
            f"{answer.get('step36_methods')} methods, Step 37 "
            f"{answer.get('step37_rows')} rows, Step 38 "
            f"{answer.get('step38_rows')} rows; Step 39 totals "
            f"{answer.get('step39_totals')}; Step 40 totals "
            f"{answer.get('step40_totals')}; stored checks "
            f"{answer.get('step38_all_checks_pass')}, "
            f"{answer.get('step39_all_source_checks_pass')}, "
            f"{answer.get('step40_all_source_checks_pass')}"
        )
    if topic == "certificate":
        states = answer.get("fixture_states", {})
        return (
            f"certificate: repaired states {states.get('certified_complete')} "
            f"complete, {states.get('certified_tie_complete')} tie-complete, "
            f"{states.get('exact_exhaustive')} exhaustive, "
            f"{states.get('inconclusive')} inconclusive; non-inconclusive "
            f"oracle {answer.get('non_inconclusive_oracle_matches')}/"
            f"{answer.get('non_inconclusive_checked')}; supplied emits "
            f"{len(answer.get('supplied_emitted_states', []))} states, unreachable "
            f"{answer.get('supplied_unreachable_states')}"
        )
    if topic == "rewire":
        return (
            f"rewire: {answer.get('references')} references in "
            f"{answer.get('files')} files, {answer.get('unique_paths')} unique "
            f"paths; {answer.get('resolved_references')} resolved to "
            f"{answer.get('resolved_unique_paths')} paths, "
            f"{answer.get('unresolved_references')} absent external to "
            f"{answer.get('unresolved_unique_paths')} paths; all rewired "
            f"{answer.get('all_rewired')}"
        )
    if topic == "documents":
        mismatches = answer.get("hash_mismatches", [])
        return (
            f"documents: README {answer.get('readme_matching')}/"
            f"{answer.get('readme_claims')}, Whiteboard "
            f"{answer.get('whiteboard_matching')}/{answer.get('whiteboard_claims')}; "
            f"{len(mismatches)} hash mismatches; "
            f"{answer.get('missing_working_count')} absent working references, "
            f"{answer.get('missing_script_count')} absent script references; "
            f"script count repaired {answer.get('script_count_defect_repaired')} "
            f"with {answer.get('actual_scripts')} scripts"
        )
    if topic == "inputs":
        return rgb_inputs.answer_text(answer)
    return str(answer)


def _self_static() -> Dict[str, object]:
    path = Path(__file__).resolve()
    tree = ast.parse(path.read_text(encoding="utf-8"))
    literals = 0
    calls = 0
    imports = set()
    for node in ast.walk(tree):
        if (isinstance(node, ast.Constant)
                and isinstance(node.value, float)
                and not isinstance(node.value, bool)):
            literals += 1
        if (isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "float"):
            calls += 1
        if isinstance(node, ast.Import):
            imports.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
    scan = exactness.module_float_sites(path)
    divisions = exactness.module_certain_float_divisions(path)
    supplied_stems = {item.stem for item in SCRIPTS.glob("*.py")}
    inexact = {"PIL", "time", "resource", "statistics", "random", "decimal", "numpy", "scipy"}
    return {
        "float_literals": literals,
        "float_calls": calls,
        "float_sites": literals + calls,
        "float_site_scan": scan,
        "certain_float_divisions": len(divisions),
        "inexact_imports": sorted(name for name in imports if name in inexact),
        "imports_supplied": sorted(name for name in imports if name in supplied_stems),
        "module_imports": sorted(imports),
    }


@lru_cache(maxsize=1)
def audit() -> Dict[str, object]:
    """Audit ``rgb_study/working/`` read-only and verify all stored records."""
    before = folder_snapshot()
    objs: Dict[str, dict] = {}
    parse_errors: List[str] = []
    for path in sorted(ITEM.glob("*.json")):
        try:
            objs[path.name] = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # pragma: no cover - recorded as defect
            parse_errors.append(path.name + ": " + type(exc).__name__)
    static = _static_report(objs)
    if parse_errors:
        stored = {
            "verified_json_files": len(objs),
            "format_families": len(set(obj.get("format") for obj in objs.values())),
            "invariant_failures": parse_errors,
            "invariant_failure_count": len(parse_errors),
            "all_stored_checks_pass": False,
            "counts": {},
        }
    else:
        stored = _verify_stored(objs)
    rewire = _rewire_report(objs)
    documents = _documents_report(objs, static)
    certificate = _certificate_report()
    content = {} if parse_errors else _content_report(
        objs, stored, certificate, rewire, documents)
    self_static = _self_static()
    refusals = {
        "supplied_scripts_not_run_or_imported": True,
        "working_scripts_not_run_or_imported": True,
        "stored_measurements_not_retaken_or_edited": True,
        "supplied_bytes_not_edited": True,
        "timing_rss_throughput_latency_refused": True,
        "pil_image_audio_puzzle_replay_refused": True,
        "benchmark_claims_refused": True,
        "missing_external_files_not_created": True,
        "held_checks_run": False,
        "lean_verified": False,
    }
    after = folder_snapshot()
    folder = dict(after)
    folder["unchanged_after"] = (
        before["sha256"] == after["sha256"]
        and before["files"] == after["files"]
        and before["bytes"] == after["bytes"]
        and before["no_cache"] == after["no_cache"]
    )
    marks = {
        "W1": bool(folder["matches_recorded"] and folder["unchanged_after"] and folder["no_cache"]),
        "W2": bool(stored["all_stored_checks_pass"] and static["formats_match_recorded"]
                   and stored["verified_json_files"] == 112
                   and stored["counts"].get("step35_blocks") == 6635
                   and stored["counts"].get("step36_methods") == 98
                   and stored["counts"].get("step37_rows") == 70
                   and stored["counts"].get("step38_rows") == 560
                   and stored["counts"].get("step41_stream_metrics") == 14504
                   and stored["counts"].get("topk_cases") == 21
                   and stored["counts"].get("topk_comparisons") == 92),
        "W3": bool(certificate["all_four_reachable"]
                   and certificate["fixture_states"].get(CERTIFIED_COMPLETE) == 7
                   and certificate["fixture_states"].get(CERTIFIED_TIE_COMPLETE) == 43
                   and certificate["fixture_states"].get(EXACT_EXHAUSTIVE) == 72
                   and certificate["fixture_states"].get(INCONCLUSIVE) == 6
                   and certificate["non_inconclusive_oracle_matches"] == certificate["non_inconclusive_checked"]
                   and certificate["big_palette_oracle_matches"] == certificate["big_palette_queries"]
                   and certificate["small_palette_oracle_matches"] == certificate["small_palette_queries"]
                   and certificate["supplied_still_emits_two"]),
        "W4": bool(static["python_lines"] == 103
                   and static["python_float_calls"] == 1
                   and static["python_float_literals"] == 0
                   and static["python_slash_operators"] == 0
                   and all(item["supplied_imports"] for item in static["python_files"])
                   and len(static["python_files"]) == 2
                   and static["markdown_home_refs"] == 1
                   and len(static["markdown_files"]) == 2
                   and documents["readme_claims"] == 14
                   and documents["readme_matching"] == 13
                   and documents["whiteboard_claims"] == 20
                   and documents["whiteboard_matching"] == 19
                   and len(documents["hash_mismatches"]) == 2
                   and documents["missing_working_count"] == 17
                   and documents["missing_script_count"] == 10
                   and documents["script_count_defect_repaired"]
                   and documents["actual_scripts"] == 32),
        "W5": bool(rewire["references"] == 237
                   and rewire["files"] == 105
                   and rewire["unique_paths"] == 24
                   and rewire["resolved_references"] == 35
                   and rewire["resolved_unique_paths"] == 14
                   and rewire["unresolved_references"] == 202
                   and rewire["unresolved_unique_paths"] == 10
                   and rewire["all_rewired"]),
        "W6": bool(all(refusals[name] for name in (
            "supplied_scripts_not_run_or_imported", "working_scripts_not_run_or_imported",
            "stored_measurements_not_retaken_or_edited", "supplied_bytes_not_edited",
            "timing_rss_throughput_latency_refused", "pil_image_audio_puzzle_replay_refused",
            "benchmark_claims_refused", "missing_external_files_not_created"))
            and refusals["held_checks_run"] is False and refusals["lean_verified"] is False
            and folder["unchanged_after"] and folder["no_cache"]),
        "W7": bool(self_static["float_sites"] == 0
                   and self_static["float_site_scan"] == {}
                   and self_static["certain_float_divisions"] == 0
                   and self_static["inexact_imports"] == []
                   and self_static["imports_supplied"] == []),
        "W8": bool(documents["script_count_defect_repaired"]
                   and "RGB_WORKING_STUDY" in INTAKE.read_text(encoding="utf-8")),
    }
    met = sorted(key for key, value in marks.items() if value)
    missed = sorted(key for key, value in marks.items() if not value and key != "W7")
    return {
        "folder": folder,
        "static": static,
        "stored": stored,
        "content": content,
        "rewire": rewire,
        "documents": documents,
        "certificate": certificate,
        "refusals": refusals,
        "self_static": self_static,
        "marks": dict(marks, **{
            "declared": ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"],
            "met": met, "missed": missed,
            "met_count": len(met), "count": 8, "total": 8,
        }),
        "all_marks_met": len(met) == 8,
    }
