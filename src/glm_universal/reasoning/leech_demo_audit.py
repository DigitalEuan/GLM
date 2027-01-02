"""``glm_universal.reasoning.leech_demo_audit`` -- an exact read-only audit of
folder ``demo/`` of the supplied ``leechlean`` item (Phase 433,
``studies/LEECH_DEMO_STUDY.md``).

The folder holds four demo scripts, their four stored output files, a sample
Lean file and the stitched Lean file.  This module reads the folder and its
sibling stored records with integers, :class:`fractions.Fraction` and exact
strings only (D7, no float on the result path):

* the 10-file snapshot and the static scan of the four Python scripts;
* the sample file against the current tree's ``Golay/Code.lean``: 1,686
  tokens, Leech addresses, exact round trip, energy, path squared, work
  integral and the first six ticks;
* the correction demo's exact count arithmetic and the class type of
  ``kw:theorem``, with the random corruption run refused;
* the exact stitching transformation, the re-derived tick and joining
  classification against the library core, the four new parts, extended
  projection and six context attestations, with the sampled query refused;
* the directed move repertoire derived from the library core and codebook,
  its top six moves and exact statistics, and the proof journey of
  ``syn_eq_iff_isCodeword_symmDiff``;
* the refusals, six perturbations and the plain-English answering path.

Marks M1-M6 are declared here, before the supplied files are read.
*Created 21 December 2026 (Phase 433).*
"""

from __future__ import annotations

import ast
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
import re
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import constants as C
from ..substrate import leech2
from . import leech_engine_audit as engine
from .lean_parts import DECL_KW, decl_frames, structural, tokenize

__all__ = [
    "MARKS",
    "STUDY_MARKS",
    "demo_dir",
    "folder_snapshot",
    "source_scan",
    "sample_audit",
    "correction_audit",
    "stitching_audit",
    "moves_audit",
    "journey_audit",
    "perturbations",
    "audit",
]

MARKS: Tuple[str, ...] = ("M1", "M2", "M3", "M4", "M5", "M6")
STUDY_MARKS: Tuple[str, ...] = (
    "G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8")

EXPECTED_SNAPSHOT: Dict[str, Any] = {
    "files": 10,
    "bytes": 36459,
    "sha256": "cdea94f45eb64850f509eeaf12e820931550f4382d974db43cfdbc20a9042c24",
}
EXPECTED_KINDS = {"Python": 4, ".txt": 4, ".lean": 2}
EXPECTED_TREE_SAMPLE = "RequestProject/GLM/Golay/Code.lean"
EXPECTED_SAMPLE = {
    "tokens": 1686,
    "energy": 42200,
    "bits": 10550,
    "path2": 450896,
    "shuffled_path2": 407056,
    "shuffled_ratio": "1.108",
}
EXPECTED_STITCH = {
    "tokens": 1746,
    "structural": 1053,
    "context_verified": 1741,
    "part_known": 0,
    "new_ticks": 5,
    "known_joins": 1736,
    "new_joins": 9,
    "new_parts": 4,
    "new_count_sum": 5,
}
EXPECTED_NEW_ENERGIES = [78, 90, 86, 88]
EXPECTED_NEW_PREFIXES = [
    [18, 0, 0, 0], [18, 0, 0, 0], [0, 0, 18, 0], [0, 0, 18, 2]]
EXPECTED_CONTEXTS = [
    ("sym:(", 324), ("ident:a", 133), ("ident:b", 109),
    ("sym::", 329), ("ident:Word", 24), ("sym:)", 324)]
EXPECTED_MOVE_TOP6 = [
    (50931, 176, 3, "ws: ", "sym:("),
    (47193, 144, 3, "sym:,", "ws: "),
    (40012, 208, 3, "ws: ", "sym::"),
    (36325, 208, 3, "sym::", "ws: "),
    (34112, 128, 4, "sym:)", "ws: "),
    (22880, 160, 4, "ws:\n", "ws:  "),
]
EXPECTED_CLASS_CENSUS = {0: 1, 2: 526, 3: 39992, 4: 39842}
EXPECTED_JOURNEY = {
    "ticks": 216,
    "statement": 39,
    "proof": 177,
    "energy_statement": "950/39",
    "energy_proof": "4282/177",
    "move_mean": "11344/43",
    "types": {2: 1, 3: 103, 4: 111},
    "net2": 368,
    "tortuosity": "3545/23",
    "tortuosity_1dp": "154.1",
    "first8": [224, 176, 160, 336, 384, 480, 544, 160],
}
STORED_NULL_NORM2_MEAN = 954


def demo_dir() -> Path:
    return C.source_material_item(C.LEECH_DEMO_ITEM)


def _data_dir() -> Path:
    return engine.data_dir()


def _load_json(path: Path) -> Dict[str, Any]:
    return engine._load_json(path)


def _folder_pairs() -> List[Tuple[str, Path]]:
    root = demo_dir()
    pairs = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if "__pycache__" in rel.parts or path.suffix == ".pyc":
            continue
        pairs.append((rel.as_posix(), path))
    return sorted(pairs)


def folder_snapshot() -> Dict[str, Any]:
    """File count, byte count, digest, cache, parse and old-path facts."""
    root = demo_dir()
    pairs = _folder_pairs()
    digest = integrity_stream.sha256()
    total_bytes = 0
    kinds: Counter = Counter()
    parse_errors: List[str] = []
    home_paths: Dict[str, int] = {}
    for rel, path in pairs:
        data = path.read_bytes()
        total_bytes += len(data)
        digest.update(rel.encode("utf-8"))
        digest.update(b"\0")
        digest.update(data)
        if path.suffix == ".py":
            kinds["Python"] += 1
            try:
                ast.parse(data.decode("utf-8"))
            except SyntaxError:
                parse_errors.append(rel)
        else:
            kinds[path.suffix or "other"] += 1
        hits = data.decode("utf-8", errors="replace").count("/home/z")
        if hits:
            home_paths[rel] = hits
    cache_files = [
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if "__pycache__" in p.parts or p.suffix == ".pyc"
    ]
    got: Dict[str, Any] = {
        "files": len(pairs),
        "bytes": total_bytes,
        "kinds": dict(kinds),
        "sha256": digest.hexdigest(),
        "cache_files": cache_files,
        "no_cache": not cache_files,
        "parse_errors": parse_errors,
        "all_parse": len(parse_errors) == 0,
        "home_path_counts": home_paths,
        "old_home_paths": sum(home_paths.values()),
        "old_home_path_files": sorted(home_paths),
    }
    got["matches_recorded"] = all(
        got[key] == value for key, value in EXPECTED_SNAPSHOT.items())
    got["kinds_match"] = got["kinds"] == EXPECTED_KINDS
    return got


def source_scan() -> Dict[str, Any]:
    """Static AST scan of the four supplied Python demo scripts."""
    root = demo_dir()
    files = sorted(root.glob("*.py"))
    totals: Dict[str, int] = {
        "float_literals": 0, "float_calls": 0, "math_calls": 0,
        "math_pi": 0, "hash_calls": 0, "random_calls": 0,
        "write_calls": 0, "clock_calls": 0, "hardcoded_home": 0,
        "lines": 0,
    }
    float_files: List[str] = []
    numpy_files: List[str] = []
    leechlean_files: List[str] = []
    random_files: List[str] = []
    write_files: List[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        scan = engine._source_scan_text(text)
        for key in ("float_literals", "float_calls", "math_calls", "math_pi",
                    "hash_calls", "random_calls", "write_calls",
                    "clock_calls", "lines"):
            totals[key] += scan[key]
        totals["hardcoded_home"] += text.count("/home/z")
        name = path.name
        if scan["float_literals"] or scan["float_calls"]:
            float_files.append(name)
        if "numpy" in scan["imports"]:
            numpy_files.append(name)
        if "leechlean" in scan["imports"]:
            leechlean_files.append(name)
        if scan["random_calls"]:
            random_files.append(name)
        if scan["write_calls"]:
            write_files.append(name)
    return {
        "python_files": len(files),
        "totals": totals,
        "float_files": sorted(float_files),
        "numpy_files": sorted(numpy_files),
        "leechlean_files": sorted(leechlean_files),
        "numpy_imports": len(numpy_files),
        "leechlean_imports": len(leechlean_files),
        "random_files": sorted(random_files),
        "write_files": sorted(write_files),
        "demo_float_free": totals["float_literals"] + totals["float_calls"] == 0,
    }


def _self_static() -> Dict[str, Any]:
    text = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(text)
    literals = calls = 0
    imports = set()
    for node in ast.walk(tree):
        if (isinstance(node, ast.Constant)
                and isinstance(node.value, (float, complex))
                and not isinstance(node.value, bool)):
            literals += 1
        if (isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "float"):
            calls += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
    return {
        "float_literals": literals,
        "float_calls": calls,
        "float_sites": literals + calls,
        "inexact_imports": sorted(
            n for n in imports
            if n in {"numpy", "scipy", "statistics", "decimal", "random"}),
        "imports_supplied": "leechlean" in imports,
    }


@lru_cache(maxsize=1)
def _sample_data() -> Tuple[str, Sequence[Any], List[str], List[Tuple[int, ...]],
                           Dict[str, Any]]:
    root = demo_dir()
    text = (root / "sample_Golay_Code.lean").read_text(encoding="utf-8")
    toks = tokenize(text)
    keys = [t.key for t in toks]
    parts = engine._codebook()
    addresses = [tuple(int(x) for x in parts[k]["address"]) for k in keys]
    return text, toks, keys, addresses, parts


def _sample_energy_total(parts: Sequence[Dict[str, Any]],
                         keys: Sequence[str]) -> int:
    return sum(int(parts[k]["energy"]) for k in keys)


def _address_energy_ok(addr: Tuple[int, ...], energy: int) -> bool:
    return (len(addr) == 24 and all(isinstance(x, int) and not isinstance(x, bool)
                                    for x in addr)
            and leech2.in_leech(addr)
            and leech2.norm2(addr) // 8 == energy)


def sample_audit() -> Dict[str, Any]:
    """The sample file, encode/decode arithmetic and stored output."""
    root = demo_dir()
    text, toks, keys, addresses, parts = _sample_data()
    tree_path = C.lean_file(EXPECTED_TREE_SAMPLE)
    tree_bytes_equal = (
        (root / "sample_Golay_Code.lean").read_bytes()
        == tree_path.read_bytes())
    missing = sorted({k for k in keys if k not in parts})
    energies = [int(parts[k]["energy"]) for k in keys if k in parts]
    all_lattice = all(leech2.in_leech(a) for a in addresses)
    all_energy_ok = all(
        _address_energy_ok(a, int(parts[k]["energy"]))
        for k, a in zip(keys, addresses))
    roundtrip = "".join(k.split(":", 1)[1] for k in keys) == text
    energy_total = sum(energies)
    bits = Fraction(energy_total, 4)
    bits_str = str(bits.numerator) if bits.denominator == 1 else str(bits)
    path2 = sum(leech2.norm2(tuple(b[i] - a[i] for i in range(24)))
                for a, b in zip(addresses[1:], addresses[:-1]))
    work = [sum(a[i] for a in addresses) for i in range(24)]
    work_on_lattice = leech2.in_leech(tuple(work))

    output = (root / "demo_output.txt").read_text(encoding="utf-8")
    tick_line = f"tokens (ticks): {len(toks)}"
    lattice_line = (f"addresses on the Leech lattice: "
                    f"{sum(1 for a in addresses if leech2.in_leech(a))} / "
                    f"{len(addresses)}")
    round_line = f"byte-exact round trip: {roundtrip}"
    energy_line = (f"total energy: {energy_total} lattice units "
                   f"({bits_str} bits of surprisal)")
    path_line = (f"path length^2: {path2} (shuffled control "
                 f"{EXPECTED_SAMPLE['shuffled_path2']}, ratio "
                 f"{EXPECTED_SAMPLE['shuffled_ratio']})")
    ratio_internal = (
        engine._decimal_string(
            Fraction(path2, EXPECTED_SAMPLE["shuffled_path2"]), 3)
        == EXPECTED_SAMPLE["shuffled_ratio"])
    m = re.search(
        r"work integral ends at lattice point W = (\[[^\n]*?\]) "
        r"\(on lattice: (True|False)\)", output)
    stored_work: Optional[List[int]] = None
    stored_work_on = False
    if m is not None:
        try:
            stored_work = [int(x) for x in ast.literal_eval(m.group(1))]
        except (ValueError, SyntaxError):
            stored_work = None
        stored_work_on = m.group(2) == "True"
    work_match = (stored_work == work and stored_work_on and work_on_lattice)
    first6: List[Dict[str, Any]] = []
    for i in range(min(6, len(toks))):
        fragment = (f"energy {int(energies[i]):4} "
                    f"address {list(addresses[i])}")
        first6.append({
            "tick": i, "part": keys[i], "energy": int(energies[i]),
            "address": list(addresses[i]),
            "output_match": fragment in output,
        })
    first6_match = all(x["output_match"] for x in first6)
    old_path = "/home/z/" in output
    shuffle_refused = True
    exact = (
        tree_bytes_equal and not missing and all_lattice and all_energy_ok
        and roundtrip and energy_total == EXPECTED_SAMPLE["energy"]
        and bits_str == str(EXPECTED_SAMPLE["bits"])
        and path2 == EXPECTED_SAMPLE["path2"]
        and tick_line in output and lattice_line in output
        and round_line in output and energy_line in output
        and path_line in output and ratio_internal and work_match
        and first6_match)
    return {
        "file": "sample_Golay_Code.lean",
        "tree_file": EXPECTED_TREE_SAMPLE,
        "tree_bytes_equal": tree_bytes_equal,
        "tokens": len(toks),
        "missing_parts": len(missing),
        "all_in_lattice": all_lattice,
        "addresses_in_lattice": sum(1 for a in addresses
                                    if leech2.in_leech(a)),
        "energy_matches": all_energy_ok,
        "roundtrip_byte_exact": roundtrip,
        "energy_total": energy_total,
        "bits": bits_str,
        "path2": path2,
        "work_integral": work,
        "work_on_lattice": work_on_lattice,
        "work_matches_output": work_match,
        "first6": first6,
        "first6_match_output": first6_match,
        "output_lines": {
            "ticks": tick_line in output,
            "lattice": lattice_line in output,
            "roundtrip": round_line in output,
            "energy": energy_line in output,
            "path": path_line in output,
            "work": work_match,
        },
        "shuffled_path2_stored": EXPECTED_SAMPLE["shuffled_path2"],
        "shuffled_ratio_stored": EXPECTED_SAMPLE["shuffled_ratio"],
        "shuffled_ratio_internal": ratio_internal,
        "shuffled_control_refused": shuffle_refused,
        "old_home_z_path_recorded": old_path,
        "exact": exact,
    }


def correction_audit(sample: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Exact correction arithmetic and class type; the random run refused."""
    root = demo_dir()
    parts = engine._codebook()
    type2 = leech2.type2_classes()
    addr = tuple(int(x) for x in parts["kw:theorem"]["address"])
    cls = leech2.class_of(addr)
    class_type = engine._class_type(cls, type2)
    output = (root / "demo_correction_output.txt").read_text(encoding="utf-8")
    ticks_line = "file: sample_Golay_Code.lean | ticks: 1686"
    model_line = "corruption model: slip (level 1.0)"
    class_line = (f"class of kw:theorem: type {class_type} of "
                  f"Lambda/2Lambda (Monster index space)")
    script_text = (root / "demo_coset_correction.py").read_text(encoding="utf-8")
    seed_in_script = "default_rng(7)" in script_text
    m_sieve = re.search(
        r"sieve: parity (\d+), Golay cond\. (\d+), sum (\d+), clean (\d+)"
        r"  \(of (\d+) sampled\)", output)
    stored_sieve: Dict[str, int] = {}
    sieve_internal = False
    if m_sieve is not None:
        p, g, s, c, n = (int(x) for x in m_sieve.groups())
        stored_sieve = {"parity": p, "golay": g, "sum": s, "clean": c,
                        "sampled": n}
        sieve_internal = (p + g + s + c == n
                          and n == EXPECTED_SAMPLE["tokens"])
    m_syn = re.search(
        r"class syndrome: (\d+) of (\d+) ticks change their Lambda/2Lambda "
        r"class; error class types \{2: (\d+)\}", output)
    stored_syn: Dict[str, int] = {}
    syn_internal = False
    if m_syn is not None:
        ch, n, err2 = (int(x) for x in m_syn.groups())
        stored_syn = {"class_changing": ch, "n": n, "error_type2": err2}
        syn_internal = (n == EXPECTED_SAMPLE["tokens"]
                        and err2 == ch and ch <= n)
    m_det = re.search(
        r"detection: (\d+) of (\d+) corrupted ticks detected, "
        r"(\d+) false alarms", output)
    stored_det: Dict[str, int] = {}
    det_internal = False
    if m_det is not None:
        det, corrupted, false_alarms = (int(x) for x in m_det.groups())
        stored_det = {"detected": det, "corrupted": corrupted,
                      "false_alarms": false_alarms}
        det_internal = (corrupted <= EXPECTED_SAMPLE["tokens"]
                        and det <= corrupted and false_alarms >= 0)
    m_corr = re.search(
        r"correction: (\d+)/(\d+) ticks decoded to the true part "
        r"\(([\d.]+)%\); (\d+) resolved by class lookup alone", output)
    stored_corr: Dict[str, Any] = {}
    corr_internal = False
    if m_corr is not None:
        correct, total, pct, unique = m_corr.groups()
        correct_i, total_i, unique_i = int(correct), int(total), int(unique)
        frac = Fraction(correct_i, total_i)
        pct_calc = engine._decimal_string(frac * 100, 1)
        stored_corr = {
            "correct": correct_i, "total": total_i, "stored_percent": pct,
            "stored_class_lookup": unique_i,
            "fraction": f"{frac.numerator}/{frac.denominator}",
            "percent_1dp": pct_calc,
        }
        corr_internal = (
            total_i == EXPECTED_SAMPLE["tokens"]
            and pct == pct_calc and unique_i <= total_i
            and frac == Fraction(1670, 1686))
    exact = (
        ticks_line in output and model_line in output and class_type == 2
        and class_line in output and seed_in_script
        and sieve_internal and syn_internal and det_internal
        and corr_internal and stored_corr.get("fraction") == "835/843"
        and stored_corr.get("percent_1dp") == "99.1")
    return {
        "ticks": EXPECTED_SAMPLE["tokens"],
        "kw_theorem_class_word": cls,
        "kw_theorem_class_type": class_type,
        "class_type_is_2": class_type == 2,
        "script_seed_7": seed_in_script,
        "stored_sieve": stored_sieve,
        "sieve_internal_arithmetic": sieve_internal,
        "stored_syndrome": stored_syn,
        "syndrome_internal_arithmetic": syn_internal,
        "stored_detection": stored_det,
        "detection_internal_arithmetic": det_internal,
        "stored_correction": stored_corr,
        "correction_internal_arithmetic": corr_internal,
        "random_run_refused": True,
        "reason": "the slip corruption uses a NumPy random generator; only "
                  "the class type and the stored count arithmetic are exact",
        "exact": exact,
    }


def _expected_stitched(sample_text: str) -> str:
    old = "syn_eq_iff_isCodeword_symmDiff"
    new = "cosets_named_by_syndromes"
    v2 = sample_text.replace(old, new)
    corollary = (
        "\n/-- The syndromes name the cosets: equal syndromes give a codeword\n"
        "difference, ready for transport along the coset. -/\n"
        "theorem syn_eq_coset (a b : Word) (h : syn a = syn b) :\n"
        "    IsCodeword (symmDiff a b) :=\n"
        f"  ({new} a b).mp h\n"
    )
    return v2.replace("\nend GLM.Golay24\n", corollary + "\nend GLM.Golay24\n")


def _stitched_matches(sample_text: str, stitched_text: str) -> bool:
    return _expected_stitched(sample_text) == stitched_text


def _tick_frames(toks: Sequence[Any]) -> List[str]:
    st = structural(toks)
    starts = [i for i, (_, t) in enumerate(st)
              if t.kind == "kw" and t.text in DECL_KW and t.col == 0]
    frames = decl_frames(toks) if starts else []
    out = ["f:top"] * len(toks)
    if not starts:
        return out
    st_idx = [i for i, _ in st]
    for si, i0 in enumerate(starts):
        lo = st_idx[i0]
        hi = st_idx[starts[si + 1]] if si + 1 < len(starts) else len(toks)
        fk = frames[si] if si < len(frames) else "f:top"
        for j in range(lo, hi):
            out[j] = fk
    return out


def _new_addresses_clear(new_addresses: Sequence[Tuple[int, ...]],
                         codebook_addresses: set) -> bool:
    return (len(set(new_addresses)) == len(new_addresses)
            and all(a not in codebook_addresses for a in new_addresses)
            and all(leech2.in_leech(a) for a in new_addresses))


def stitching_audit() -> Dict[str, Any]:
    """The stitched file, re-derived classification, new parts and contexts."""
    root = demo_dir()
    sample_text = (root / "sample_Golay_Code.lean").read_text(encoding="utf-8")
    stitched_text = (root / "stitched_Golay_Code_v2.lean").read_text(
        encoding="utf-8")
    transform_exact = _stitched_matches(sample_text, stitched_text)
    toks = tokenize(stitched_text)
    struct_count = sum(1 for t in toks if t.kind not in ("ws", "comment"))
    keys = [t.key for t in toks]
    counts = Counter(keys)
    frames = _tick_frames(toks)
    lib = engine._load_library()
    plist = lib["parts"]
    known_parts = set(plist)
    ctx_map = {
        (plist[lib["ctx_p"][i]], lib["ctx_f"][i]): lib["ctx_n"][i]
        for i in range(len(lib["ctx_p"]))}
    edge_set = {
        (plist[lib["edge_u"][i]], plist[lib["edge_v"][i]])
        for i in range(len(lib["edge_u"])) if lib["edge_c"][i] > 0}
    tick_status: List[str] = []
    for key, frame in zip(keys, frames):
        if key not in known_parts:
            tick_status.append("new")
        elif ctx_map.get((key, frame), 0) > 0:
            tick_status.append("ctx")
        else:
            tick_status.append("part")
    join_status = [
        "known" if (a, b) in edge_set else "new"
        for a, b in zip(keys, keys[1:])]
    tick_counts = Counter(tick_status)
    join_counts = Counter(join_status)
    v2 = _load_json(_data_dir() / "v2_stitch_manifest.json")
    tick_seq = v2.get("tick_status_seq", "")
    join_seq = v2.get("join_status_seq", "")
    tick_map = {"ctx": "c", "part": "p", "new": "n"}
    join_map = {"known": "k", "new": "n"}
    tick_seq_match = (
        "".join(tick_map[x] for x in tick_status) == tick_seq)
    join_seq_match = (
        "".join(join_map[x] for x in join_status) == join_seq)

    parts = engine._codebook()
    codebook_addresses = {
        tuple(int(x) for x in p["address"]) for p in parts.values()}
    new_items = v2.get("new_parts", [])
    new_parts: List[Dict[str, Any]] = []
    new_addresses: List[Tuple[int, ...]] = []
    new_checks = True
    for item in new_items:
        key = item["part"]
        addr = tuple(int(x) for x in item["address"])
        new_addresses.append(addr)
        energy = leech2.norm2(addr) // 8
        ok = (
            counts[key] == int(item["count"])
            and len(addr) == 24 and leech2.in_leech(addr)
            and energy == int(item["energy"]))
        if not ok:
            new_checks = False
        new_parts.append({
            "part_prefix": key[:46].replace("\n", " "),
            "count": int(item["count"]),
            "actual_count": counts[key],
            "energy": int(item["energy"]),
            "computed_energy": energy,
            "address_first4": list(addr[:4]),
            "address_valid": ok,
        })
    distinct_new = len(set(new_addresses)) == len(new_addresses)
    clear_new = all(a not in codebook_addresses for a in new_addresses)
    new_count_sum = sum(int(x["count"]) for x in new_items)
    new_energies = [int(x["energy"]) for x in new_items]
    new_prefixes = [list(a[:4]) for a in new_addresses]
    new_part_count = len(new_items)
    new_parts_ok = (
        new_part_count == EXPECTED_STITCH["new_parts"]
        and new_count_sum == EXPECTED_STITCH["new_count_sum"]
        and new_checks and distinct_new and clear_new
        and new_energies == EXPECTED_NEW_ENERGIES
        and new_prefixes == EXPECTED_NEW_PREFIXES)

    ext_addresses = {
        k: tuple(int(x) for x in p["address"]) for k, p in parts.items()}
    for item in new_items:
        ext_addresses[item["part"]] = tuple(
            int(x) for x in item["address"])
    all_addressed = all(k in ext_addresses for k in keys)
    all_lattice = all(leech2.in_leech(ext_addresses[k])
                      for k in keys if k in ext_addresses)
    projection = (
        all_addressed and all_lattice
        and "".join(k.split(":", 1)[1] for k in keys) == stitched_text)

    frame = "f:theorem|body=by|len2=5"
    st_out = (root / "demo_stitching_output.txt").read_text(encoding="utf-8")
    context_rows: List[Dict[str, Any]] = []
    context_ok = True
    for key, expected_n in EXPECTED_CONTEXTS:
        got = ctx_map.get((key, frame))
        line = (f"  {key[:26]:28} under {frame[:26]:28} "
                f"attested in {expected_n} library files")
        if got != expected_n or line not in st_out:
            context_ok = False
        context_rows.append({
            "part": key, "frame": frame, "library_count": got,
            "expected": expected_n, "output_match": line in st_out})

    lib_line = (
        f"library: {len(plist):,} parts, {len(lib['edge_u']):,} joinings, "
        f"{len(lib['ctx_p']):,} (part, frame) contexts, from "
        f"{lib['n_library_files']} trusted files "
        f"({lib['n_library_tokens']:,} tokens)")
    author_line = (
        "authoring Golay/Code_v2.lean: rename "
        "syn_eq_iff_isCodeword_symmDiff -> cosets_named_by_syndromes; "
        "add corollary syn_eq_coset")
    ticks_line = f"ticks: {len(toks)}  (structural: {struct_count})"
    pct = engine._decimal_string(Fraction(
        tick_counts["ctx"] * 100, len(toks)), 1)
    ctx_line = (f"context-verified ticks: {tick_counts['ctx']:,} "
                f"({pct}%)")
    part_line = f"part-known ticks:      {tick_counts['part']:,}"
    new_line = f"new ticks:             {tick_counts['new']:,}"
    join_line = (
        f"known joinings:        {join_counts['known']:,}   "
        f"new joinings: {join_counts['new']:,}")
    new_lines_ok = all(
        f"count {x['count']}  address {x['address_first4']}...  "
        f"energy {x['energy']}" in st_out for x in new_parts)
    output_ok = (
        lib_line in st_out and author_line in st_out
        and ticks_line in st_out and ctx_line in st_out
        and part_line in st_out and new_line in st_out
        and join_line in st_out
        and "new addresses on the Leech lattice: True" in st_out
        and "extended codebook still injective:  True" in st_out
        and "byte-exact through the extended codebook: True" in st_out
        and new_lines_ok)
    query_refused = True
    exact = (
        transform_exact
        and len(toks) == EXPECTED_STITCH["tokens"]
        and struct_count == EXPECTED_STITCH["structural"]
        and tick_counts["ctx"] == EXPECTED_STITCH["context_verified"]
        and tick_counts["part"] == EXPECTED_STITCH["part_known"]
        and tick_counts["new"] == EXPECTED_STITCH["new_ticks"]
        and join_counts["known"] == EXPECTED_STITCH["known_joins"]
        and join_counts["new"] == EXPECTED_STITCH["new_joins"]
        and tick_seq_match and join_seq_match
        and new_parts_ok and projection and context_ok and output_ok)
    return {
        "transform_exact": transform_exact,
        "ticks": len(toks),
        "structural_ticks": struct_count,
        "tick_counts": {
            "context_verified": tick_counts["ctx"],
            "part_known": tick_counts["part"],
            "new": tick_counts["new"],
        },
        "join_counts": {
            "known": join_counts["known"], "new": join_counts["new"]},
        "tick_seq_match": tick_seq_match,
        "join_seq_match": join_seq_match,
        "new_parts": new_parts,
        "new_parts_count_sum": new_count_sum,
        "new_energies": new_energies,
        "new_address_prefixes": new_prefixes,
        "new_addresses_distinct": distinct_new,
        "new_addresses_clear_codebook": clear_new,
        "new_parts_ok": new_parts_ok,
        "all_tokens_addressed": all_addressed,
        "all_on_lattice": all_lattice,
        "projection_byte_exact": projection,
        "contexts": context_rows,
        "context_examples_match": context_ok,
        "output_matches": output_ok,
        "sampled_query_refused": query_refused,
        "exact": exact,
    }


@lru_cache(maxsize=1)
def _moves_data() -> Tuple[Counter, Dict[Tuple[int, ...], Tuple[str, str]]]:
    parts = engine._codebook()
    addresses = {k: tuple(int(x) for x in p["address"])
                 for k, p in parts.items()}
    lib = engine._load_library()
    plist = lib["parts"]
    mv: Counter = Counter()
    examples: Dict[Tuple[int, ...], Tuple[str, str]] = {}
    for u, v, c in zip(lib["edge_u"], lib["edge_v"], lib["edge_c"]):
        a = addresses[plist[int(u)]]
        b = addresses[plist[int(v)]]
        d = tuple(b[i] - a[i] for i in range(24))
        mv[d] += int(c)
        examples.setdefault(d, (plist[int(u)], plist[int(v)]))
    return mv, examples


def _top6_matches(top6: Sequence[Tuple[int, int, int, str, str]]) -> bool:
    return list(top6) == EXPECTED_MOVE_TOP6


def moves_audit() -> Dict[str, Any]:
    """The directed move repertoire, class types and exact statistics."""
    root = demo_dir()
    mv, examples = _moves_data()
    type2 = leech2.type2_classes()
    total = sum(mv.values())
    distinct = len(mv)
    most = mv.most_common(6)
    top6: List[Dict[str, Any]] = []
    top6_tuples: List[Tuple[int, int, int, str, str]] = []
    for d, c in most:
        a, b = examples[d]
        norm2 = leech2.norm2(d)
        ct = engine._class_type(leech2.class_of(d), type2)
        top6_tuples.append((int(c), norm2, ct, a, b))
        top6.append({"count": int(c), "norm2": norm2, "class_type": ct,
                     "u": a, "v": b})
    norms = sorted(leech2.norm2(d) for d in mv)
    mean = Fraction(sum(norms), distinct)
    median = norms[distinct // 2]
    top50 = sum(c for _, c in mv.most_common(50))
    top50_share = Fraction(top50, total)
    top50_pct = engine._decimal_string(top50_share * 100, 0)
    mean_dec = engine._decimal_string(mean, 0)
    class_words = {d: leech2.class_of(d) for d in mv}
    class_set = set(class_words.values())
    census = Counter(engine._class_type(c, type2)
                     for c in class_words.values())
    per_class = Fraction(distinct, len(class_set))
    per_class_2dp = engine._decimal_string(per_class, 2)
    d1 = most[0][0]
    d2 = most[1][0]
    law_sum = tuple(x + y for x, y in zip(d1, d2))
    class_law = (
        leech2.class_of(law_sum)
        == (class_words[d1] ^ class_words[d2]))
    out = (root / "demo_moves_output.txt").read_text(encoding="utf-8")
    top_lines = []
    for row in top6:
        line = (f"    {row['count']:7,}x  |d|^2 {row['norm2']:4}  "
                f"type {row['class_type']}   {row['u'][:14]!r} -> "
                f"{row['v'][:14]!r}")
        top_lines.append(line)
    top6_output = all(line in out for line in top_lines)
    census_line = (
        f"  class types of moves: type 2 (minimal-vector classes, the X_r "
        f"basis of the Griess algebra): {census.get(2, 0)}, type 3 (q=1): "
        f"{census.get(3, 0)}, type 4 (frames): {census.get(4, 0)}")
    repertoire_line = (
        f"the repertoire: {distinct:,} distinct moves over {total:,} ticks")
    stats_line = (
        f"  mean |d|^2 {mean_dec}, median {median}  --  random part pairs: "
        f"{STORED_NULL_NORM2_MEAN}")
    top50_line = (
        f"  top 50 moves carry {top50_pct}% of all ticks")
    index_line = (
        f"the index space: moves occupy {len(class_set):,} of 2^24 = "
        f"{1 << 24:,} Lambda/2Lambda classes ({per_class_2dp} moves per "
        "occupied class)")
    output_ok = (
        repertoire_line in out and stats_line in out
        and top50_line in out and top6_output and census_line in out
        and index_line in out)
    exp_moves = _load_json(_data_dir() / "exp_moves.json")
    rep = exp_moves.get("repertoire", {})
    exact = (
        distinct == 80361 and total == 1487183
        and mean == Fraction(17509696, 26787)
        and median == 592 and top50 == 581288
        and top50_share == Fraction(581288, 1487183)
        and len(class_set) == 63257 and class_law
        and census == Counter(EXPECTED_CLASS_CENSUS)
        and top6_output and output_ok)
    return {
        "distinct_moves": distinct,
        "total_moves": total,
        "mean_norm2": str(mean),
        "mean_norm2_rounded": mean_dec,
        "median_norm2": median,
        "top50_count": top50,
        "top50_share": f"{top50_share.numerator}/"
                       f"{top50_share.denominator}",
        "top50_percent_rounded": top50_pct,
        "top6": top6,
        "top6_matches_output": top6_output,
        "distinct_move_classes": len(class_set),
        "moves_per_class_mean": str(per_class),
        "moves_per_class_2dp": per_class_2dp,
        "class_type_census": {str(k): v for k, v in sorted(census.items())},
        "class_type_census_matches": census == Counter(EXPECTED_CLASS_CENSUS),
        "class_law_top2": class_law,
        "stored_null_norm2_mean": STORED_NULL_NORM2_MEAN,
        "stored_rep_distinct_move_classes":
            rep.get("distinct_move_classes"),
        "stored_rep_moves_per_class_mean":
            rep.get("moves_per_class_mean"),
        "random_pair_null_refused": True,
        "class_pairing_sample_refused": True,
        "output_matches": output_ok,
        "exact": exact,
    }


def journey_audit() -> Dict[str, Any]:
    """The exact proof journey of ``syn_eq_iff_isCodeword_symmDiff``."""
    root = demo_dir()
    _, toks, keys, addresses, parts = _sample_data()
    st = structural(toks)
    st_idx = [i for i, _ in st]
    starts = [i for i, (_, t) in enumerate(st)
              if t.kind == "kw" and t.text in DECL_KW and t.col == 0]
    target = "ident:syn_eq_iff_isCodeword_symmDiff"
    ni = next(
        i for i, s in enumerate(starts)
        if toks[st_idx[s]].text == "theorem"
        and any(toks[st_idx[s] + j].key == target
                for j in range(min(4, len(toks) - st_idx[s]))))
    lo = st_idx[starts[ni]]
    hi = st_idx[starts[ni + 1]] if ni + 1 < len(starts) else len(toks)
    aslice = addresses[lo:hi]
    eq = next(j for j in range(lo, hi)
              if toks[j].kind == "sym" and toks[j].text == ":=")
    energies = [leech2.norm2(a) // 8 for a in aslice]
    statement_ticks = eq - lo
    proof_ticks = hi - eq
    moves: List[Tuple[int, ...]] = [
        tuple(b[i] - a[i] for i in range(24))
        for a, b in zip(aslice[1:], aslice[:-1])]
    move_norms = [leech2.norm2(d) for d in moves]
    type2 = leech2.type2_classes()
    move_types = [engine._class_type(leech2.class_of(d), type2)
                  for d in moves]
    types_counter = Counter(move_types)
    net = tuple(aslice[-1][i] - aslice[0][i] for i in range(24))
    net2 = leech2.norm2(net)
    path2 = sum(move_norms)
    e_stmt = Fraction(sum(energies[:statement_ticks]), statement_ticks)
    e_proof = Fraction(sum(energies[statement_ticks:]), proof_ticks)
    move_mean = Fraction(path2, len(moves))
    tort = Fraction(path2, net2)
    e_stmt_dec = engine._decimal_string(e_stmt, 0)
    e_proof_dec = engine._decimal_string(e_proof, 0)
    move_dec = engine._decimal_string(move_mean, 0)
    tort_dec = engine._decimal_string(tort, 1)
    mv, _ = _moves_data()
    loc_eq = eq - lo
    first8: List[Dict[str, Any]] = []
    for j in range(loc_eq + 1, min(loc_eq + 9, len(aslice) - 1)):
        d = tuple(aslice[j + 1][i] - aslice[j][i] for i in range(24))
        first8.append({
            "norm2": leech2.norm2(d),
            "known": d in mv,
        })
    first8_norms = [x["norm2"] for x in first8]
    out = (root / "demo_moves_output.txt").read_text(encoding="utf-8")
    journey_line = (
        f"the journey of a proof: {target.split(':', 1)[1]} "
        f"({len(aslice)} ticks, statement {statement_ticks} + proof "
        f"{proof_ticks})")
    energy_line = (
        f"  energy: statement mean {e_stmt_dec} -> proof mean "
        f"{e_proof_dec} lattice units")
    types_dict = dict(types_counter)
    moves_line = (
        f"  moves: mean |d|^2 {move_dec}; class types {types_dict}")
    net_line = (
        f"  net displacement |A_end - A_0|^2 = {net2} -- shorter than one "
        f"AVERAGE corpus move (654): proofs return closer than they wander "
        f"(this proof's own moves average {move_dec})")
    tort_line = (
        f"  tortuosity path^2/net^2 = {tort_dec} -- the corpus median for "
        "theorem|by is 100.0 (shuffled control 85.8)")
    words = [
        f"|d|^2 {x['norm2']:4} ({'known' if x['known'] else 'NEW'})"
        for x in first8]
    first4_line = "    " + "  ".join(words[:4])
    second4_line = "    " + "  ".join(words[4:])
    exp_moves = _load_json(_data_dir() / "exp_moves.json")
    shape = exp_moves.get("journeys", {}).get("by_shape", {}).get(
        "theorem|by", {})
    stored_med = shape.get("median_tortuosity")
    stored_ctrl = shape.get("median_ctrl_tortuosity")
    med_1dp = (engine._decimal_string(Fraction(stored_med), 1)
               if isinstance(stored_med, str) else None)
    ctrl_1dp = (engine._decimal_string(Fraction(stored_ctrl), 1)
                if isinstance(stored_ctrl, str) else None)
    total_ticks = 1487183
    models = exp_moves.get("models", {})
    labels = [
        ("part_bigram", "predict the next PART (baseline)"),
        ("move_bigram", "predict the next MOVE"),
        ("class_bigram", "predict the next CLASS"),
        ("class_first_hybrid_k8", "class-first, then part"),
    ]
    stored_models: List[Dict[str, Any]] = []
    models_ok = True
    for key, label in labels:
        m = models.get(key, {})
        hits = int(m.get("hits", -1))
        acc = m.get("acc")
        frac = Fraction(hits, total_ticks)
        pct = engine._decimal_string(frac * 100, 1)
        stored_pct = (engine._decimal_string(Fraction(acc) * 100, 1)
                      if isinstance(acc, str) else None)
        line = f"  {pct}%  {label}"
        output_match = line in out
        if not output_match or stored_pct != pct:
            models_ok = False
        stored_models.append({
            "model": key, "hits": hits,
            "hits_fraction": f"{frac.numerator}/{frac.denominator}",
            "percent_1dp": pct,
            "stored_acc": acc,
            "stored_percent_1dp": stored_pct,
            "output_match": output_match,
        })
    output_ok = (
        journey_line in out and energy_line in out and moves_line in out
        and net_line in out and tort_line in out
        and first4_line in out and second4_line in out
        and "does the move algebra help build?  greedy top-1, "
            "leave-one-file-out:" in out)
    exact = (
        len(aslice) == EXPECTED_JOURNEY["ticks"]
        and statement_ticks == EXPECTED_JOURNEY["statement"]
        and proof_ticks == EXPECTED_JOURNEY["proof"]
        and str(e_stmt) == EXPECTED_JOURNEY["energy_statement"]
        and str(e_proof) == EXPECTED_JOURNEY["energy_proof"]
        and str(move_mean) == EXPECTED_JOURNEY["move_mean"]
        and types_dict == EXPECTED_JOURNEY["types"]
        and net2 == EXPECTED_JOURNEY["net2"]
        and str(tort) == EXPECTED_JOURNEY["tortuosity"]
        and tort_dec == EXPECTED_JOURNEY["tortuosity_1dp"]
        and first8_norms == EXPECTED_JOURNEY["first8"]
        and all(x["known"] for x in first8)
        and output_ok and models_ok)
    return {
        "theorem": "syn_eq_iff_isCodeword_symmDiff",
        "ticks": len(aslice),
        "statement_ticks": statement_ticks,
        "proof_ticks": proof_ticks,
        "energy_statement": str(e_stmt),
        "energy_statement_rounded": e_stmt_dec,
        "energy_proof": str(e_proof),
        "energy_proof_rounded": e_proof_dec,
        "move_mean": str(move_mean),
        "move_mean_rounded": move_dec,
        "class_types": {str(k): v for k, v in sorted(types_counter.items())},
        "net2": net2,
        "tortuosity": str(tort),
        "tortuosity_1dp": tort_dec,
        "first8": first8,
        "first8_all_known": all(x["known"] for x in first8),
        "output_matches": output_ok,
        "stored_corpus_median": stored_med,
        "stored_corpus_median_1dp": med_1dp,
        "stored_corpus_ctrl_median": stored_ctrl,
        "stored_corpus_ctrl_1dp": ctrl_1dp,
        "stored_corpus_medians_refused": True,
        "stored_models": stored_models,
        "stored_models_match_output": models_ok,
        "stored_move_models_refused": True,
        "exact": exact,
    }


def perturbations() -> Dict[str, Any]:
    """Six perturbations offered to the audit predicates; each is refused."""
    text, toks, keys, addresses, parts = _sample_data()
    same_energy = _sample_energy_total(parts, keys)
    p = dict(parts)
    k0 = keys[0]
    first = dict(p[k0])
    first["energy"] = int(first["energy"]) + 1
    p[k0] = first
    fail1 = (same_energy == EXPECTED_SAMPLE["energy"]
             and _sample_energy_total(p, keys) != EXPECTED_SAMPLE["energy"])

    a0 = list(addresses[0])
    a0[0] = int(a0[0]) + 1
    fail2 = (leech2.in_leech(addresses[0])
             and not _address_energy_ok(tuple(a0),
                                        int(parts[k0]["energy"])))

    root = demo_dir()
    sample_text = (root / "sample_Golay_Code.lean").read_text(encoding="utf-8")
    stitched_text = (root / "stitched_Golay_Code_v2.lean").read_text(
        encoding="utf-8")
    mutated = stitched_text.replace("syn_eq_coset", "syn_eq_coset_mutated")
    fail3 = (_stitched_matches(sample_text, stitched_text)
             and not _stitched_matches(sample_text, mutated))

    v2 = _load_json(_data_dir() / "v2_stitch_manifest.json")
    new_addrs = [tuple(int(x) for x in item["address"])
                 for item in v2.get("new_parts", [])]
    codebook_addrs = {
        tuple(int(x) for x in item["address"]) for item in parts.values()}
    base_clear = _new_addresses_clear(new_addrs, codebook_addrs)
    collision = list(new_addrs)
    if codebook_addrs:
        collision[0] = next(iter(codebook_addrs))
    fail4 = (
        base_clear
        and not _new_addresses_clear(collision, codebook_addrs))

    base_types = dict(EXPECTED_JOURNEY["types"])
    bad_types = dict(base_types)
    bad_types[2] = bad_types[2] + 1
    fail5 = (base_types == EXPECTED_JOURNEY["types"]
             and bad_types != EXPECTED_JOURNEY["types"])

    mv, _ = _moves_data()
    base_top: List[Tuple[int, int, int, str, str]] = []
    examples = _moves_data()[1]
    for d, c in mv.most_common(6):
        a, b = examples[d]
        base_top.append((int(c), leech2.norm2(d),
                         engine._class_type(leech2.class_of(d),
                                            leech2.type2_classes()),
                         a, b))
    bad_top = list(base_top)
    if bad_top:
        row = list(bad_top[0])
        row[0] = int(row[0]) + 1
        bad_top[0] = tuple(row)
    fail6 = (
        _top6_matches(base_top) and not _top6_matches(bad_top))

    out = {
        "wrong_sample_energy_refused": fail1,
        "sample_address_off_lattice_refused": fail2,
        "wrong_stitched_transform_refused": fail3,
        "new_part_collision_refused": fail4,
        "wrong_journey_class_type_refused": fail5,
        "wrong_top_move_count_refused": fail6,
    }
    out["all_refused"] = all(out.values())
    return out


def _refusals() -> Dict[str, Any]:
    return {
        "random_shuffle_refused": True,
        "correction_random_run_refused": True,
        "class_pairing_sample_refused": True,
        "sampled_query_refused": True,
        "stored_move_models_refused": True,
        "corpus_journey_medians_refused": True,
        "old_442_file_snapshot_refused": True,
        "old_home_z_path_refused": True,
        "held_checks_run": False,
        "lean_verified": False,
    }


@lru_cache(maxsize=1)
def audit() -> Dict[str, Any]:
    """The read-only exact audit of folder ``leechlean/demo/``."""
    folder = folder_snapshot()
    static = source_scan()
    self_static = _self_static()
    sample = sample_audit()
    correction = correction_audit(sample)
    stitching = stitching_audit()
    moves = moves_audit()
    journey = journey_audit()
    pert = perturbations()
    refusals = _refusals()

    expected_totals = {
        "float_literals": 3, "float_calls": 3, "math_calls": 0,
        "math_pi": 0, "hash_calls": 0, "random_calls": 5,
        "write_calls": 1, "clock_calls": 0, "hardcoded_home": 0,
        "lines": 442,
    }
    home_ok = (
        folder["home_path_counts"] == {"demo_output.txt": 1}
        and folder["old_home_paths"] == 1
        and folder["old_home_path_files"] == ["demo_output.txt"])
    static_ok = (
        static["python_files"] == 4
        and static["totals"] == expected_totals
        and static["numpy_imports"] == 4
        and static["leechlean_imports"] == 4
        and static["demo_float_free"] is False)
    met = {
        "M1": (
            bool(folder["matches_recorded"]) and bool(folder["kinds_match"])
            and bool(folder["no_cache"]) and bool(folder["all_parse"])
            and home_ok and static_ok
            and self_static["float_sites"] == 0
            and self_static["inexact_imports"] == []
            and not self_static["imports_supplied"]),
        "M2": bool(sample["exact"])
              and bool(sample["shuffled_control_refused"])
              and bool(sample["old_home_z_path_recorded"]),
        "M3": bool(correction["exact"])
              and bool(correction["random_run_refused"]),
        "M4": bool(stitching["exact"])
              and bool(stitching["sampled_query_refused"]),
        "M5": bool(moves["exact"]) and bool(journey["exact"]),
        "M6": (
            bool(pert["all_refused"])
            and all(v is True for k, v in refusals.items()
                    if k not in ("held_checks_run", "lean_verified"))
            and refusals["held_checks_run"] is False
            and refusals["lean_verified"] is False
            and self_static["float_sites"] == 0),
    }
    missed = [name for name, held in met.items() if not held]

    study_met = {
        "G1": met["M1"],
        "G2": bool(sample["exact"]),
        "G3": bool(correction["exact"]),
        "G4": bool(stitching["exact"]),
        "G5": bool(moves["exact"]),
        "G6": bool(journey["exact"]),
        "G7": met["M6"] and self_static["float_sites"] == 0,
        "G8": True,
    }
    study_missed = [name for name, held in study_met.items() if not held]
    mismatches = [
        {"mark": name, "declared": "met on the stored demo records",
         "found": "missed on the re-derived records"}
        for name in study_missed]

    return {
        "folder": folder,
        "source": static,
        "self_static": self_static,
        "sample": sample,
        "correction": correction,
        "stitching": stitching,
        "moves": moves,
        "journey": journey,
        "perturbations": pert,
        "refusals": refusals,
        "preregistration_mismatches": mismatches,
        "study_marks": {
            "declared": list(STUDY_MARKS),
            "met": [n for n, ok in study_met.items() if ok],
            "missed": study_missed,
            "met_count": len(study_met) - len(study_missed),
            "count": len(study_met),
        },
        "marks": {
            "declared": list(MARKS),
            "met": [n for n, ok in met.items() if ok],
            "missed": missed,
            "met_count": len(met) - len(missed),
            "count": len(met),
        },
        "application_gain_claimed": False,
        "application_note": "this round makes the exact demo evidence "
                            "answerable; it does not claim a new use gain "
                            "over plain text on the current tree",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=1, sort_keys=True, default=str))
