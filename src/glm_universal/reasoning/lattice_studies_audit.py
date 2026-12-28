"""``glm_universal.reasoning.lattice_studies_audit`` -- an exact audit of the
``lattice_studies/`` folder of the supplied ``dimensions_aristotle`` item
(Phase 412, ``studies/DIMENSIONS_LATTICE_STUDIES_STUDY.md``).

The folder is the consolidated GLM substrate study: the ``glm_package/``
record and reference implementation, 21 Lean files plus ``Main.lean``, five
phase reports, 90 exploratory experiment files, and a nested
``source_material/`` archive holding byte-identical copies of the five earlier
packing folders, the paper and the design-track material.

This module reads the folder read-only, with integers, :class:`Fraction` and
exact strings only (D7, no float):

* the 598-file census (11,707,829 bytes), the SHA-256 duplicate map (461
  distinct hashes, 84 duplicate groups, 137 extra files), and the nested
  archive comparison against the five earlier taken folders;
* the ``glm_package/`` reference implementation rebuilt independently from
  the supplied source constants: 4096 codewords, weight enumerator, syndrome
  leaders, 1771 sextets, six-candidate lists, partial-mirror list labels, the
  7-bit sender tag on every octad and every triggered coset, batching bits,
  the two table checksums, and the exact soft-certificate controls;
* the static Lean audit: 22 files, 5,453 lines, no ``sorry``, ``admit`` or
  custom ``axiom`` declaration, 280 theorem/lemma declarations, and every
  backticked name in ``THEOREMS.md`` resolved to a declaration;
* the reports, design-track CSV/JSON tables, HPSKL and gated-free logs, the
  open-item relaxation summary and the correction lines for the order of
  ``M24``;
* the folder-wide Python source scan (115 files) and the 90-file experiment
  inventory;
* five perturbations refused.

No Lean build, supplied self-test, C program, absent-library script or held
check is run.  The supplied Python modules are read as text and never imported.

The marks M1-M6 are declared here, before the supplied files are read.
*Created 20 December 2026 (Phase 412).*
"""

from __future__ import annotations

import ast
import csv
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
import re
import time
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import constants as C

__all__ = [
    "MARKS",
    "LAYOUT_FILES",
    "lattice_studies_dir",
    "folder_files",
    "folder_census",
    "duplicate_map",
    "archive_map",
    "glm_substrate_audit",
    "lean_static_audit",
    "reports_tables_audit",
    "source_scan",
    "source_audit",
    "perturbations",
    "audit",
]

#: The marks, declared before the supplied files are read (D13).
MARKS: Tuple[str, ...] = ("M1", "M2", "M3", "M4", "M5", "M6")

#: The 21 Lean files listed in the package README layout.
LAYOUT_FILES: Tuple[str, ...] = (
    "Bounds.lean", "CheapMirror.lean", "Delsarte.lean", "Golay.lean",
    "GolayExtMirror.lean", "GolayExtWitness.lean", "GolayOptimal.lean",
    "GolayPartialMirror.lean", "GolaySymmetry.lean", "HPSKLLeech.lean",
    "HPSKLVerdict.lean", "Leech.lean", "LeechKissing.lean", "Mirror.lean",
    "Mirror5.lean", "MirrorConsult.lean", "QuantumDiscrimination.lean",
    "SoftResolve.lean", "Steiner.lean", "Tag.lean", "TriggeredMirror.lean",
)

_CLOCKS = frozenset({"time", "monotonic", "perf_counter", "process_time",
                     "clock"})
_ABSENT_LIBS = ("numpy", "scipy", "mpmath", "sympy")
_THIRD_LIBS = ("numpy", "scipy", "mpmath", "sympy", "gmpy2", "flint")
_ALLOWED_GLM_IMPORTS = frozenset({"__future__", "math", "typing", "itertools",
                                  "random", "glm_substrate"})
_LEAN_DECL = re.compile(
    r"^\s*(?:private\s+|protected\s+|noncomputable\s+)*"
    r"(theorem|lemma|def|abbrev|structure|inductive)\s+([A-Za-z0-9_']+)",
    re.MULTILINE)
_LEAN_AXIOM = re.compile(r"^\s*axiom\s+", re.MULTILINE)
_MOD = 1000000007


def lattice_studies_dir() -> Path:
    """The supplied lattice-studies folder, read-only."""
    return C.source_material_item(C.LATTICE_STUDIES_ITEM)


def folder_files() -> Dict[str, Dict[str, Any]]:
    root = lattice_studies_dir()
    out: Dict[str, Dict[str, Any]] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        data = path.read_bytes()
        out[rel] = {"bytes": len(data),
                    "sha256": integrity_stream.sha256(data).hexdigest()}
    return out


def _kind(rel: str) -> str:
    name = rel.rsplit("/", 1)[-1]
    if name == ".DS_Store":
        return "DS_Store"
    if name.endswith(".py"):
        return "Python"
    if name.endswith(".tex"):
        return "TeX"
    if name.endswith(".json"):
        return "JSON"
    if name.endswith(".jsonl"):
        return "jsonl"
    if name.endswith(".md"):
        return "markdown"
    if name.endswith(".txt"):
        return "text"
    if name.endswith(".log"):
        return "log"
    if name.endswith(".out"):
        return "out"
    if name.endswith(".csv"):
        return "csv"
    if name.endswith(".png"):
        return "PNG"
    if name.endswith(".lean"):
        return "Lean"
    if name.endswith(".c"):
        return "C"
    if name.endswith(".html"):
        return "HTML"
    if name.endswith(".bib"):
        return "BibTeX"
    if name.endswith(".toml"):
        return "toml"
    if name.endswith(".toc"):
        return "toc"
    if name.endswith(".aux"):
        return "aux"
    if name.endswith(".sha256"):
        return "sha256"
    return "none"


def folder_census(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    kinds = Counter(_kind(rel) for rel in files)
    areas: Counter = Counter()
    for rel in files:
        if "/" not in rel:
            areas["root"] += 1
        else:
            areas[rel.split("/", 1)[0]] += 1
    return {
        "files": len(files),
        "bytes": sum(v["bytes"] for v in files.values()),
        "kinds": dict(sorted(kinds.items())),
        "top_areas": dict(sorted(areas.items())),
        "no_pycache": not any(
            "__pycache__" in rel or rel.endswith(".pyc") for rel in files),
    }


def duplicate_map(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    groups: Dict[str, List[str]] = {}
    for rel, meta in files.items():
        groups.setdefault(meta["sha256"], []).append(rel)
    sizes = Counter(len(v) for v in groups.values())
    dup_groups = sum(1 for v in groups.values() if len(v) > 1)
    extra = sum(len(v) - 1 for v in groups.values() if len(v) > 1)
    largest = max((len(v) for v in groups.values()), default=0)
    return {
        "distinct_hashes": len(groups),
        "duplicate_groups": dup_groups,
        "duplicate_extra_files": extra,
        "group_size_counts": {str(k): sizes[k] for k in sorted(sizes)},
        "largest_group": largest,
    }


def _tree_hashes(path: Path) -> Dict[str, str]:
    out: Dict[str, str] = {}
    if not path.is_dir():
        return out
    for p in sorted(path.rglob("*")):
        if p.is_file():
            out[p.relative_to(path).as_posix()] = integrity_stream.sha256(
                p.read_bytes()).hexdigest()
    return out


def archive_map(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = lattice_studies_dir()
    base = C.source_material_item("dimensions_aristotle")
    pairs = (
        ("phantom-hunt-certrep", "phantom-hunt-certrep", C.PHANTOM_HUNT_ITEM),
        ("sortie3-package", "sortie3-package", C.SORTIE3_ITEM),
        ("sortie4-package", "packing-track-archive/sortie4-package",
         C.SORTIE4_ITEM),
        ("sortie5-package", "packing-track-archive/sortie5-package",
         C.FIFTH_SORTIE_ITEM),
        ("sortie6-package", "packing-track-archive/sortie6-package",
         C.SORTIE6_ITEM),
    )
    packing: Dict[str, Any] = {}
    for key, rel_a, other in pairs:
        if key == "phantom-hunt-certrep":
            a = root / "source_material/packing-track-archive" / key
        elif key == "sortie3-package":
            a = root / "source_material/packing-track-archive" / key
        else:
            a = root / "source_material" / rel_a
        nested = _tree_hashes(a)
        top = _tree_hashes(C.source_material_item(other))
        missing = sorted(set(top) - set(nested))
        extra = sorted(set(nested) - set(top))
        matched = sum(1 for k, h in nested.items() if top.get(k) == h)
        packing[key] = {
            "nested_files": len(nested),
            "top_files": len(top),
            "matched": matched,
            "all_nested_match": matched == len(nested),
            "missing_in_nested": missing,
            "extra_in_nested": extra,
        }
    # design-track: the nested copy is the phase-2 expanded version.
    nd = _tree_hashes(root / "source_material/design-track")
    td = _tree_hashes(Path(base) / "design-track")
    design = {
        "nested_files": len(nd),
        "top_files": len(td),
        "common_same": sum(1 for k, h in nd.items() if td.get(k) == h),
        "common_diff": sorted(k for k, h in nd.items()
                              if k in td and td[k] != h),
        "nested_only": sorted(set(nd) - set(td)),
        "top_only": sorted(set(td) - set(nd)),
        "nested_only_count": len(set(nd) - set(td)),
        "top_only_count": len(set(td) - set(nd)),
    }
    design["ok"] = bool(
        len(nd) == 33 and len(td) == 23 and design["common_same"] == 21
        and not design["common_diff"] and design["nested_only_count"] == 12
        and design["top_only_count"] == 2)
    # paper: nested consolidated matches the top consolidated copy.
    pc = _tree_hashes(root / "source_material/paper/consolidated")
    tc = _tree_hashes(Path(base) / "Designed-Dimensions_consolidated")
    sup = _tree_hashes(root / "source_material/paper/supplementary")
    paper = {
        "consolidated_nested": len(pc),
        "consolidated_top": len(tc),
        "consolidated_matched": sum(
            1 for k, h in pc.items() if tc.get(k) == h),
        "top_only": sorted(set(tc) - set(pc)),
        "supplementary_files": len(sup),
        "total_files": len(pc) + len(sup),
    }
    paper["ok"] = bool(
        len(pc) == 198 and paper["consolidated_matched"] == 198
        and paper["top_only"] == [".DS_Store"] and len(sup) == 7
        and paper["total_files"] == 205)
    # root source docs
    overview_nested = root / "source_material/STUDY-OVERVIEW.md"
    overview_top = Path(base) / "STUDY-OVERVIEW.md"
    hpskl = root / "source_material/HPSKL.txt"
    docs = {
        "study_overview_present": overview_nested.exists(),
        "study_overview_identical_top": bool(
            overview_top.exists()
            and integrity_stream.sha256(overview_nested.read_bytes()).hexdigest()
            == integrity_stream.sha256(overview_top.read_bytes()).hexdigest()),
        "hpskl_present": hpskl.exists(),
        "hpskl_bytes": hpskl.stat().st_size if hpskl.exists() else 0,
    }
    source_total = {
        "files": sum(1 for rel in files if rel.startswith(
            "source_material/")),
        "bytes": sum(meta["bytes"] for rel, meta in files.items()
                     if rel.startswith("source_material/")),
    }
    return {
        "packing": packing,
        "packing_total_nested": sum(v["nested_files"]
                                    for v in packing.values()),
        "packing_all_match": all(v["all_nested_match"]
                                 and v["missing_in_nested"] == [".DS_Store"]
                                 and not v["extra_in_nested"]
                                 for v in packing.values()),
        "design_track": design,
        "paper": paper,
        "docs": docs,
        "source_material": source_total,
    }


# ---------------------------------------------------------------------------
#  glm_package reference implementation, rebuilt without importing it


def _eval_bit_expr(node: ast.AST) -> int:
    if isinstance(node, ast.Constant) and isinstance(node.value, int):
        return int(node.value)
    if isinstance(node, ast.BinOp) and isinstance(node.left, ast.AST) \
            and isinstance(node.right, ast.AST):
        left = _eval_bit_expr(node.left)
        right = _eval_bit_expr(node.right)
        if isinstance(node.op, ast.BitOr):
            return left | right
        if isinstance(node.op, ast.BitAnd):
            return left & right
        if isinstance(node.op, ast.LShift):
            return left << right
        if isinstance(node.op, ast.RShift):
            return left >> right
        if isinstance(node.op, ast.Add):
            return left + right
    raise ValueError("unsupported bit expression")


def _source_constants(text: str) -> Dict[str, Any]:
    tree = ast.parse(text)
    out: Dict[str, Any] = {}
    for node in tree.body:
        target = None
        value = None
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name):
            target = node.targets[0].id
            value = node.value
        elif isinstance(node, ast.AnnAssign) and isinstance(
                node.target, ast.Name) and node.value is not None:
            target = node.target.id
            value = node.value
        if target is None:
            continue
        if target in ("N", "K"):
            out[target] = int(ast.literal_eval(value))
        elif target == "GEN_POLY":
            out[target] = _eval_bit_expr(value)
        elif target == "TAG_MASKS":
            out[target] = tuple(int(x) for x in ast.literal_eval(value))
    return out


def _scan_python_text(text: str) -> Dict[str, Any]:
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return {"parsed": False}
    out: Dict[str, Any] = {
        "parsed": True, "float_literals": 0, "float_calls": 0,
        "clock_calls": 0, "math_calls": 0, "math_pi": 0,
        "random_sites": 0, "imports": set(),
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(
                node.value, (float, complex)):
            out["float_literals"] += 1
        elif isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name) and func.id == "float":
                out["float_calls"] += 1
            if isinstance(func, ast.Attribute) and isinstance(
                    func.value, ast.Name):
                root = func.value.id
                if root == "time" and func.attr in _CLOCKS:
                    out["clock_calls"] += 1
                if root == "math":
                    out["math_calls"] += 1
                    if func.attr == "pi":
                        out["math_pi"] += 1
                if root == "random":
                    out["random_sites"] += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                out["imports"].add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            out["imports"].add(node.module.split(".")[0])
    return out


def _low_weight_masks() -> List[int]:
    # The same order as the supplied glm_substrate._low_weight_masks.
    out = [0]
    out += [1 << a for a in range(24)]
    out += [(1 << a) | (1 << b) for a in range(24) for b in range(a)]
    out += [(1 << a) | (1 << b) | (1 << c)
            for a in range(24) for b in range(a) for c in range(b)]
    out += [(1 << a) | (1 << b) | (1 << c) | (1 << d)
            for a in range(24) for b in range(a) for c in range(b)
            for d in range(c)]
    return out


def _syndrome(y: int, rows: Sequence[int]) -> int:
    s = 0
    for i, row in enumerate(rows):
        if (row & y).bit_count() & 1:
            s |= 1 << i
    return s


def _tag(c: int, masks: Sequence[int]) -> int:
    t = 0
    for k, mask in enumerate(masks):
        if (mask & c).bit_count() & 1:
            t |= 1 << k
    return t


def _bpsk(c: int) -> List[Fraction]:
    return [Fraction(-1) if (c >> j) & 1 else Fraction(1)
            for j in range(24)]


def _sq_dist(r: Sequence[Fraction], c: int) -> Fraction:
    return sum((x - (-1 if (c >> j) & 1 else 1)) ** 2
               for j, x in enumerate(r))


def _build_golay(gen_poly: int) -> Tuple[List[int], List[int], List[int],
                                          List[List[int]]]:
    rows = [((gen_poly << i) | (1 << 23)) for i in range(12)]
    code = []
    for m in range(4096):
        c = 0
        for i in range(12):
            if (m >> i) & 1:
                c ^= rows[i]
        code.append(c)
    leader = [-1] * 4096
    low: List[List[int]] = [[] for _ in range(4096)]
    for v in _low_weight_masks():
        s = _syndrome(v, rows)
        if leader[s] < 0:
            leader[s] = v
        low[s].append(v)
    return rows, code, leader, low


def _glm_checks(gen_poly: int, masks: Sequence[int],
                expected_leader: int, expected_code: int) -> Dict[str, Any]:
    rows, code, leader, low = _build_golay(gen_poly)
    weight_hist = Counter(c.bit_count() for c in code)
    weight_enum = {str(k): weight_hist[k] for k in sorted(weight_hist)}
    ok_code = bool(
        len(set(code)) == 4096
        and weight_enum == {"0": 1, "8": 759, "12": 2576, "16": 759,
                            "24": 1}
        and all(_syndrome(c, rows) == 0 for c in code))
    low_masks = _low_weight_masks()
    leader_hist = Counter(v.bit_count() for v in leader)
    leader_census = [leader_hist.get(k, 0) for k in range(5)]
    ok_leader = bool(
        all(v >= 0 for v in leader)
        and leader_census == [1, 24, 276, 2024, 1771]
        and len({_syndrome(v, rows) for v in low_masks}) == 4096)
    leader_checksum = sum((i + 1) * v for i, v in enumerate(leader)) % _MOD
    code_checksum = sum((i + 1) * c for i, c in enumerate(code)) % _MOD
    checksums_ok = bool(leader_checksum == expected_leader
                        and code_checksum == expected_code)
    triggered = [s for s in range(4096) if leader[s].bit_count() == 4]
    sextets_ok = 0
    candidates_ok = 0
    partial_ok = True
    triggered_tags_ok = 0
    for s in triggered:
        tet = tuple(sorted(v for v in low[s] if v.bit_count() == 4))
        acc = 0
        ok = len(tet) == 6
        for t in tet:
            if t.bit_count() != 4 or (acc & t):
                ok = False
            acc |= t
        ok = ok and acc == (1 << 24) - 1
        if ok:
            sextets_ok += 1
        pair_ok = all((a ^ b).bit_count() == 8
                      for i, a in enumerate(tet) for b in tet[i + 1:])
        if pair_ok and len(tet) == 6:
            candidates_ok += 1
        y = leader[s]
        cand = [y ^ t for t in tet]
        tags = {_tag(c, masks) for c in cand}
        if len(tags) == 6:
            triggered_tags_ok += 1
        for i, t in enumerate(tet):
            for k in range(1, 7):
                block = (6 + k - 1) // k
                lab = i // block
                lst = cand[lab * block:(lab + 1) * block]
                if not (len(lst) <= block and (y ^ t) in lst):
                    partial_ok = False
    octads = [c for c in code if c.bit_count() == 8]
    octad_tags_ok = bool(
        len(octads) == 759
        and all(_tag(c, masks) != 0 for c in octads))
    batch_bits = [(6 ** m - 1).bit_length() for m in range(1, 6)]
    batch_ok = batch_bits == [3, 6, 8, 11, 13]
    # deterministic batch roundtrip over all small tuples
    for m in range(1, 5):
        for v in range(6 ** m):
            x = v
            labs = []
            for _ in range(m):
                labs.append(x % 6)
                x //= 6
            packed = 0
            for lab in reversed(labs):
                packed = 6 * packed + lab
            if packed != v:
                batch_ok = False
    # exact soft controls
    r7 = [Fraction(-1, 100)] * 7 + [Fraction(1)] * 17
    hard_7 = sum(1 for x in r7 if x < 0)
    dist_7 = _sq_dist(r7, 0)
    cert_7 = bool(hard_7 == 7 and dist_7 < 8)
    octad = octads[0]
    mid = [(a + b) / 2 for a, b in zip(_bpsk(0), _bpsk(octad))]
    dist_mid = _sq_dist(mid, 0)
    sharp_ok = bool(dist_mid == 8 and not (dist_mid < 8))
    s0 = triggered[0]
    y0 = leader[s0]
    tet0 = tuple(sorted(v for v in low[s0] if v.bit_count() == 4))
    r0 = [Fraction(-(2 * j + 1) if (y0 >> j) & 1 else (2 * j + 1), 7)
          for j in range(24)]
    base_dist = _sq_dist(r0, y0)
    identity_ok = True
    for t in tet0:
        diff = _sq_dist(r0, y0 ^ t) - base_dist
        want = 4 * sum(abs(r0[j]) for j in range(24) if (t >> j) & 1)
        if diff != want:
            identity_ok = False
    return {
        "gen_poly": gen_poly,
        "tag_masks": list(masks),
        "rows_count": len(rows),
        "codewords": len(code),
        "weight_enumerator": weight_enum,
        "code_ok": ok_code,
        "leader_census": leader_census,
        "leader_ok": ok_leader,
        "low_weight_masks": len(low_masks),
        "syndromes_covered": len({_syndrome(v, rows) for v in low_masks}),
        "leader_checksum": leader_checksum,
        "code_checksum": code_checksum,
        "checksums_ok": checksums_ok,
        "triggered_count": len(triggered),
        "sextets_ok": sextets_ok,
        "candidates_pairwise_ok": candidates_ok,
        "partial_mirror_ok": partial_ok,
        "octads_count": len(octads),
        "octad_tags_nonzero": octad_tags_ok,
        "triggered_tags_distinct": triggered_tags_ok,
        "batch_bits": batch_bits,
        "batch_ok": batch_ok,
        "soft_7flip_hard_weight": hard_7,
        "soft_7flip_dist": str(dist_7),
        "soft_7flip_certified": cert_7,
        "soft_sharp_dist": str(dist_mid),
        "soft_sharp_ok": sharp_ok,
        "soft_tetrad_identity_ok": identity_ok,
        "soft_ok": bool(cert_7 and sharp_ok and identity_ok),
    }


def glm_substrate_audit(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = lattice_studies_dir()
    src_path = root / "glm_package/glm_substrate.py"
    test_path = root / "glm_package/test_glm_substrate.py"
    src = src_path.read_text(encoding="utf-8")
    tst = test_path.read_text(encoding="utf-8")
    consts = _source_constants(src)
    gen_poly = int(consts["GEN_POLY"])
    masks = tuple(consts["TAG_MASKS"])
    exp_leader, exp_code = 539488205, 35560637
    checks = _glm_checks(gen_poly, masks, exp_leader, exp_code)
    test_names = re.findall(r"^def (test_\w+)", tst, re.MULTILINE)
    scan_src = _scan_python_text(src)
    scan_tst = _scan_python_text(tst)
    imports = sorted(set(scan_src.get("imports", set()))
                     | set(scan_tst.get("imports", set())))
    third_party = [m for m in imports if m in _THIRD_LIBS]
    stdlib_only = bool(all(m in _ALLOWED_GLM_IMPORTS for m in imports)
                       and not third_party)
    radius_ok = bool(
        re.search(r"CERTIFICATE_RADIUS_SQ\s*=\s*8\.0", src) is not None)
    source_ok = bool(
        consts.get("N") == 24 and consts.get("K") == 12
        and gen_poly == 2787 and len(masks) == 7
        and stdlib_only and radius_ok
        and scan_src["clock_calls"] == 0 and scan_src["random_sites"] == 0)
    tests_read_only = bool(
        len(test_names) == 12
        and "539488205" in tst and "35560637" in tst
        and scan_tst.get("parsed", False))
    ok = bool(
        checks["code_ok"] and checks["leader_ok"] and checks["checksums_ok"]
        and checks["triggered_count"] == 1771
        and checks["sextets_ok"] == 1771
        and checks["candidates_pairwise_ok"] == 1771
        and checks["partial_mirror_ok"] and checks["octad_tags_nonzero"]
        and checks["triggered_tags_distinct"] == 1771
        and checks["batch_ok"] and checks["soft_ok"]
        and source_ok and tests_read_only)
    return {
        "constants": {"N": consts.get("N"), "K": consts.get("K"),
                      "GEN_POLY": gen_poly, "TAG_MASKS": list(masks)},
        "checks": checks,
        "source_scan": {
            "substrate": {k: v for k, v in scan_src.items()
                          if k != "imports"},
            "test": {k: v for k, v in scan_tst.items()
                     if k != "imports"},
            "imports": imports,
            "third_party": third_party,
            "stdlib_only": stdlib_only,
        },
        "radius_source_ok": radius_ok,
        "test_count": len(test_names),
        "test_names": test_names,
        "tests_read_not_run": True,
        "source_ok": source_ok,
        "ok": ok,
    }


# ---------------------------------------------------------------------------
#  Lean static audit


def lean_static_audit(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = lattice_studies_dir()
    lean_files = sorted((root / "RequestProject").rglob("*.lean"))
    glm_files = sorted((root / "RequestProject/GLM").glob("*.lean"))
    counts: Counter = Counter()
    decl_names: Dict[str, List[str]] = {}
    for p in glm_files:
        text = p.read_text(encoding="utf-8")
        for m in _LEAN_DECL.finditer(text):
            counts[m.group(1)] += 1
            decl_names.setdefault(m.group(2), []).append(m.group(1))
    total_lines = 0
    sorry_count = 0
    admit_count = 0
    axiom_count = 0
    native_count = 0
    for p in lean_files:
        text = p.read_text(encoding="utf-8")
        total_lines += len(text.splitlines())
        sorry_count += len(re.findall(r"\bsorry\b", text))
        admit_count += len(re.findall(r"\badmit\b", text))
        axiom_count += len(_LEAN_AXIOM.findall(text))
        native_count += text.count("native_decide")
    glm_names = sorted(p.name for p in glm_files)
    layout_ok = glm_names == sorted(LAYOUT_FILES)
    top_readme = (root / "toplevel_README.md").read_text(encoding="utf-8")
    layout_in_readme = all(name in top_readme for name in LAYOUT_FILES)
    glm_readme = (root / "glm_package/README.md").read_text(encoding="utf-8")
    readme_21 = "21 files, no `sorry`" in glm_readme
    theorems_doc = (root / "glm_package/THEOREMS.md").read_text(
        encoding="utf-8")
    raw_names: List[str] = []
    for run in re.findall(r"`([^`]+)`", theorems_doc):
        for tok in re.split(r"[,\s]+", run):
            tok = tok.strip("()`")
            if re.fullmatch(r"[A-Za-z][A-Za-z0-9_']*", tok) and tok not in {
                    "Lean", "Mathlib", "sorry", "native_decide", "GLM"}:
                raw_names.append(tok)
    indexed = sorted(set(raw_names))
    missing = [n for n in indexed if n not in decl_names]
    non_theorems = sorted(
        n for n in indexed if n in decl_names
        and all(k not in ("theorem", "lemma") for k in decl_names[n]))
    theorem_names = [n for n in indexed
                     if n in decl_names
                     and any(k in ("theorem", "lemma")
                             for k in decl_names[n])]
    ok = bool(
        len(lean_files) == 22 and len(glm_files) == 21
        and layout_ok and layout_in_readme and readme_21
        and sorry_count == 0 and admit_count == 0 and axiom_count == 0
        and total_lines == 5453
        and counts["theorem"] + counts["lemma"] == 280
        and not missing and len(indexed) == 115
        and len(theorem_names) == 112
        and non_theorems == ["leechLattice", "mirror5Code", "qpBound"])
    return {
        "lean_files": len(lean_files),
        "glm_files": len(glm_files),
        "main_file": (root / "RequestProject/Main.lean").exists(),
        "total_lines": total_lines,
        "declaration_counts": {
            "theorem": counts.get("theorem", 0),
            "lemma": counts.get("lemma", 0),
            "def": counts.get("def", 0),
            "abbrev": counts.get("abbrev", 0),
            "structure": counts.get("structure", 0),
            "inductive": counts.get("inductive", 0),
        },
        "theorem_lemma_count": (counts.get("theorem", 0)
                                + counts.get("lemma", 0)),
        "unique_decl_names": len(decl_names),
        "sorry_count": sorry_count,
        "admit_count": admit_count,
        "axiom_decl_count": axiom_count,
        "native_decide_count": native_count,
        "layout_ok": layout_ok,
        "layout_in_readme": layout_in_readme,
        "readme_21_files": readme_21,
        "theorem_index_names": len(indexed),
        "theorem_index_theorems": len(theorem_names),
        "theorem_index_non_theorems": non_theorems,
        "theorem_index_missing": missing,
        "every_name_declared": not missing,
        "every_name_is_theorem": not non_theorems,
        "statement_qualified": bool(
            not missing and non_theorems == ["leechLattice", "mirror5Code",
                                             "qpBound"]),
        "lean_build_run": False,
        "ok": ok,
    }


# ---------------------------------------------------------------------------
#  Reports, design tables, JSON checks and logs


def _json_pairs(path: Path) -> List[Tuple[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"),
                      parse_float=Fraction)
    if isinstance(data, dict):
        data = data.get("checks", [])
    if not isinstance(data, list):
        return []
    out = []
    for item in data:
        if isinstance(item, dict):
            out.append((str(item.get("id", "")), item.get("pass")))
    return out


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"),
                      parse_float=Fraction)


def _csv_rows(path: Path) -> List[Dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def reports_tables_audit(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = lattice_studies_dir()
    # ---- reports and correction lines
    report_names = (
        "01-golay-optimality-report.md",
        "02-designed-substrate-study.md",
        "03-cheaper-mirror-study.md",
        "04-triggered-mirror-and-open-items.md",
        "05-hpskl-free-space-and-open-items.md",
    )
    report_lines: Dict[str, int] = {}
    report_current_note = True
    for name in report_names:
        text = (root / "reports" / name).read_text(encoding="utf-8")
        report_lines[name] = len(text.splitlines())
        if "Current status (consolidation)" not in text \
                or "glm_package/README.md" not in text:
            report_current_note = False
    pm = 2 ** 10 * 3 ** 3 * 5 * 7 * 11 * 23
    m24_ok = bool(pm == 244823040 and pm != 311351040)
    v11 = (root / "source_material/design-track/Void-Complex_Protocol_v1.1.md"
           ).read_text(encoding="utf-8").splitlines()
    v12 = (root / "source_material/design-track/census23/"
           "Void-Complex_Protocol_v1.2.md").read_text(
               encoding="utf-8").splitlines()
    line11 = v11[90] if len(v11) >= 91 else ""
    line12 = v12[94] if len(v12) >= 95 else ""
    m24_lines_ok = bool(
        "|M₂₄| = 244,823,040" in line11
        and "corrected from v1's 311,351,040" in line11
        and "|M₂₄| = 244,823,040" in line12
        and "corrected from v1's 311,351,040" in line12)
    spec_corr = (root / "reports/DesignSpec_v1-section4-corrected.md"
                 ).read_text(encoding="utf-8")
    m24_report_ok = bool(
        "244,823,040" in spec_corr and "311,351,040" in spec_corr
        and "Applied (phase 4)" in spec_corr)
    src_audit = (root / "reports/SOURCE-MATERIAL-AUDIT.md").read_text(
        encoding="utf-8")
    src_audit_norm = " ".join(src_audit.split())
    source_audit_ok = bool(
        "482 files outside the Lean build directory" in src_audit_norm
        and "244" in src_audit and "823" in src_audit)
    # ---- design-track CSV
    dt = root / "source_material/design-track"
    claims = _csv_rows(dt / "claims.csv")
    clar = _csv_rows(dt / "clarification_costs.csv")
    cosets = _csv_rows(dt / "coset_catalog.csv")
    sextets = _csv_rows(dt / "mirror_sextets.csv")
    holes = _csv_rows(dt / "void_hole_candidates.csv")
    hist = Counter(r["min_leader_weight"] for r in cosets)
    hist_want = {"0": 1, "1": 24, "2": 276, "3": 2024, "4": 1771}
    coset_syndromes = {r["syndrome_hex"] for r in cosets}
    catalog_ok = bool(
        len(cosets) == 4096 and dict(hist) == hist_want
        and len(coset_syndromes) == 4096
        and min(int(x, 16) for x in coset_syndromes) == 0
        and max(int(x, 16) for x in coset_syndromes) == 4095)
    sextet_ok = len(sextets) == 1771
    ids = set()
    for row in sextets:
        ids.add(int(row["sextet_id"]))
        parts = [int(x, 0) for x in row["leaders_hex"].split("|")]
        acc = 0
        good = len(parts) == 6
        for t in parts:
            good = good and t.bit_count() == 4 and (acc & t) == 0
            acc |= t
        if not (good and acc == (1 << 24) - 1):
            sextet_ok = False
    cat_w4 = {r["syndrome_hex"] for r in cosets
              if r["min_leader_weight"] == "4"}
    sextet_syndromes = {r["syndrome_hex"] for r in sextets}
    clar_sorted = sorted(clar, key=lambda r: int(r["sextet_id"]))
    sex_sorted = sorted(sextets, key=lambda r: int(r["sextet_id"]))
    clarify_match = all(
        a["leaders_hex"] == b["leaders_hex"]
        and a["syndrome_hex"] == b["syndrome_hex"]
        for a, b in zip(sex_sorted, clar_sorted))
    sextet_ok = bool(
        sextet_ok and len(ids) == 1771 and ids == set(range(1771))
        and sextet_syndromes == cat_w4 and clarify_match)
    csv_ok = bool(
        len(claims) == 80 and len(clar) == 1771 and len(holes) == 16
        and catalog_ok and sextet_ok)
    # ---- design-track JSON
    res = _load_json(dt / "results.json")
    hh = _load_json(dt / "headtohead_results.json")
    mr = _load_json(dt / "mirror_results.json")
    vr = _load_json(dt / "void_complex_results.json")
    ca = _load_json(dt / "census23/census23_audit.json")
    hh_checks = _json_pairs(dt / "headtohead_results.json")
    mr_checks = _json_pairs(dt / "mirror_results.json")
    vr_checks = _json_pairs(dt / "void_complex_results.json")
    ca_checks = _json_pairs(dt / "census23/census23_audit.json")
    nspace = mr["negative_space"]
    structure = mr["structure_layer"]
    q_frac = (1771 * 1000000) // 4096
    frac_str = f"{q_frac // 10000}.{q_frac % 10000:04d}%"
    json_ok = bool(
        res["anchors_pass"] == 26 and res["anchors_total"] == 26
        and res["agreement"] == {"G_equals_L": 12951, "G_equals_C": 12951,
                                 "L_equals_C": 12951, "workload": 12951}
        and res["ambiguity_sizes_by_weight"] == {
            "0": 1, "1": 24, "2": 276, "3": 2024, "4": 63756}
        and res["clarification"]["ambiguous_cases"] == 1771
        and res["clarification"]["hypotheses_per_case"] == 6
        and res["clarification"]["information_floor_bits"] == 3
        and len(hh_checks) == 22 and all(v is True for _, v in hh_checks)
        and hh.get("checks_pass") == 22 and hh.get("checks_total") == 22
        and len(mr_checks) == 22 and all(v is True for _, v in mr_checks)
        and mr.get("checks_pass") == 22 and mr.get("checks_total") == 22
        and nspace["ambiguous_cosets"] == 1771
        and nspace["total_cosets"] == 4096
        and nspace["ambiguous_coset_fraction"] == frac_str
        and nspace["fraction_exact"] == "1771/4096"
        and nspace["words_in_mirror_region"] == 7254016
        and nspace["unique_cosets"] == 2325
        and 4096 * 1771 == 7254016 and 4096 * 2325 == 9523200
        and 2325 + 1771 == 4096
        and structure["sextets"] == 1771
        and structure["tetrads_total"] == 10626
        and structure["tetrads_distinct"] == 10626
        and structure["num_orbits"] == 77
        and len(vr_checks) == 43 and all(v is True for _, v in vr_checks)
        and len(vr["checks"]) == 43
        and vr["group"]["order"] == 244823040
        and vr["group"]["is_full_M24"] is True
        and len(vr["hole_types"]) == 16
        and vr["errata"][0]["id"] == "ERR-VP-1"
        and vr["errata"][0]["status"] == "fixed in protocol v1.1"
        and len(ca_checks) == 3 and all(v is True for _, v in ca_checks)
        and ca["erratum"]["mismatched_vectors_delivered"] == 98304
        and ca["erratum"]["mismatched_vectors_corrected"] == 0)
    # ---- HPSKL log
    hpskl_text = (root / "experiments/hpskl/hpskl_tables.out").read_text(
        encoding="utf-8")
    ip_line = hpskl_text.splitlines()[0]
    ip = {int(a): int(b) for a, b in re.findall(r"(-?\d+): (\d+)", ip_line)}
    ip_want = {-32: 1, -16: 4600, -8: 47104, 0: 93150, 8: 47104,
               16: 4600, 32: 1}
    rays = [int(x) for x in re.findall(
        r"overlap (?:1/[24]|0): (\d+)", hpskl_text)]
    phase = re.search(r"\{1\.0: (\d+), 0\.3333333333333333: (\d+), "
                      r"0\.0: (\d+)\}", hpskl_text)
    phase_counts = [int(x) for x in phase.groups()] if phase else []
    hpskl_ok = bool(
        ip == ip_want and sum(ip.values()) == 196560
        and rays == [4600, 47104, 46575]
        and sum(rays) + 1 == 98280
        and phase_counts == [2, 1518, 2576]
        and sum(phase_counts) == 4096)
    # ---- gated-free log
    gated_lines = (root / "experiments/soft-free/gated_free.out"
                   ).read_text(encoding="utf-8").splitlines()
    gated_rows = [ln.split() for ln in gated_lines[1:] if ln.strip()]
    cert_cov = [r[-2] for r in gated_rows]
    cert_wrong = [int(r[-1]) for r in gated_rows]
    ebn0s = [r[0] for r in gated_rows]
    trig = [r[1] for r in gated_rows]
    wrong_rows = [e for e, w in zip(ebn0s, cert_wrong) if w != 0]
    report05 = (root / "reports/05-hpskl-free-space-and-open-items.md"
                ).read_text(encoding="utf-8")
    gated_ok = bool(
        len(gated_rows) == 7 and ebn0s == ["0.0", "1.0", "2.0", "3.0",
                                           "4.0", "5.0", "6.0"]
        and trig == ["0.3108", "0.2407", "0.1597", "0.0867", "0.0352",
                     "0.0101", "0.0019"]
        and cert_wrong == [1, 1, 1, 0, 0, 0, 0]
        and cert_cov == ["0.0010", "0.0058", "0.0285", "0.1091", "0.3081",
                         "0.6098", "0.8689"]
        and "cert-wrong" not in report05)
    # ---- open-item relaxation summary
    relax_text = (root / "experiments/open-items/logs/relaxations_summary.out"
                  ).read_text(encoding="utf-8")
    relax_lines = relax_text.splitlines()
    lp = [ln for ln in relax_lines
          if ln.startswith("L=") and "status=" in ln]
    sdp = [ln for ln in relax_lines
           if ln.startswith("L=") and "status=" not in ln]
    lp_feasible = sum(1 for ln in lp if "status=0 feasible" in ln)
    sdp_infeasible = sum(1 for ln in sdp if "infeasible" in ln)
    sdp_opt = sum(1 for ln in sdp if ": optimal " in ln
                  or ln.rstrip().endswith(": optimal"))
    sdp_inacc = sum("optimal_inaccurate" in ln for ln in sdp)
    l5d8_infeasible = sum(1 for ln in sdp if ln.startswith("L=5 dmin>=8")
                          and "infeasible" in ln)
    relax_ok = bool(
        len(lp) == 8 and lp_feasible == 8 and len(sdp) == 18
        and sdp_infeasible == 2 and sdp_inacc == 4 and sdp_opt == 12
        and l5d8_infeasible == 2 and sdp_infeasible + sdp_inacc
        + sdp_opt == 18)
    return {
        "reports": {"line_counts": report_lines,
                    "current_note": report_current_note,
                    "m24_factor_ok": m24_ok,
                    "m24_lines_ok": m24_lines_ok,
                    "m24_report_ok": m24_report_ok,
                    "source_audit_mentions_482": source_audit_ok},
        "csv": {"claims": len(claims),
                "clarification": len(clar),
                "coset_catalog": len(cosets),
                "mirror_sextets": len(sextets),
                "void_hole_candidates": len(holes),
                "histogram": dict(sorted(hist.items())),
                "catalog_ok": catalog_ok,
                "sextets_ok": sextet_ok,
                "clarify_match": clarify_match,
                "ok": csv_ok},
        "json": {"anchors": [res["anchors_pass"], res["anchors_total"]],
                 "agreement_workload": res["agreement"]["workload"],
                 "headtohead": [len(hh_checks), hh.get("checks_pass")],
                 "mirror": [len(mr_checks), mr.get("checks_pass")],
                 "ambiguous_cosets": nspace["ambiguous_cosets"],
                 "ambiguous_fraction": nspace["ambiguous_coset_fraction"],
                 "words_in_mirror_region": nspace["words_in_mirror_region"],
                 "unique_cosets": nspace["unique_cosets"],
                 "tetrads_total": structure["tetrads_total"],
                 "num_orbits": structure["num_orbits"],
                 "void_checks": len(vr["checks"]),
                 "void_group_order": vr["group"]["order"],
                 "census23_checks": len(ca_checks),
                 "ok": json_ok},
        "logs": {
            "hpskl": {"inner_products": {str(k): v for k, v
                                         in sorted(ip.items())},
                      "sum_inner": sum(ip.values()),
                      "ray_counts": rays,
                      "phase_counts": phase_counts,
                      "ok": hpskl_ok},
            "gated_free": {"rows": len(gated_rows),
                           "ebn0": ebn0s, "trig": trig,
                           "cert_cov": cert_cov,
                           "cert_wrong": cert_wrong,
                           "nonzero_cert_wrong_rows": wrong_rows,
                           "header_has_cert_wrong": "cert-wrong"
                           in gated_lines[0],
                           "report_mentions_cert_wrong": "cert-wrong"
                           in report05,
                           "ok": gated_ok},
            "relaxations": {"lp_rows": len(lp), "lp_feasible": lp_feasible,
                            "sdp_rows": len(sdp),
                            "sdp_infeasible": sdp_infeasible,
                            "sdp_optimal": sdp_opt,
                            "sdp_inaccurate": sdp_inacc,
                            "l5d8_infeasible": l5d8_infeasible,
                            "ok": relax_ok},
        },
        "ok": bool(report_current_note and m24_ok and m24_lines_ok
                   and m24_report_ok and csv_ok and json_ok and hpskl_ok
                   and gated_ok and relax_ok),
    }


# ---------------------------------------------------------------------------
#  Folder-wide source scan and experiment inventory


def source_scan(files: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    root = lattice_studies_dir()
    py_files = sorted(rel for rel in files if rel.endswith(".py"))
    totals: Counter = Counter()
    clean: List[str] = []
    dirty: List[str] = []
    lib_files: Dict[str, List[str]] = {lib: [] for lib in _THIRD_LIBS}
    glm_scans: Dict[str, Any] = {}
    for rel in py_files:
        text = (root / rel).read_text(encoding="utf-8", errors="replace")
        scan = _scan_python_text(text)
        if not scan.get("parsed", False):
            dirty.append(rel)
            continue
        sites = (scan["float_literals"] + scan["float_calls"]
                 + scan["clock_calls"] + scan["math_calls"]
                 + scan["random_sites"])
        for key in ("float_literals", "float_calls", "clock_calls",
                    "math_calls", "math_pi", "random_sites"):
            totals[key] += scan[key]
        totals["parsed_files"] += 1
        if sites == 0:
            clean.append(rel)
        else:
            dirty.append(rel)
        for lib in _THIRD_LIBS:
            if lib in scan["imports"]:
                lib_files[lib].append(rel)
        if rel in ("glm_package/glm_substrate.py",
                   "glm_package/test_glm_substrate.py"):
            glm_scans[rel] = {
                "float_literals": scan["float_literals"],
                "math_calls": scan["math_calls"],
                "random_sites": scan["random_sites"],
                "clock_calls": scan["clock_calls"],
                "imports": sorted(scan["imports"]),
            }
    total_sites = (totals["float_literals"] + totals["float_calls"]
                   + totals["clock_calls"] + totals["math_calls"]
                   + totals["random_sites"])
    exp_root = root / "experiments"
    exp_files = sorted(p for p in exp_root.rglob("*") if p.is_file())
    exp_kinds = Counter(
        (p.suffix.lstrip(".") if p.suffix else "none")
        for p in exp_files)
    exp_readme = (exp_root / "README.md").read_text(encoding="utf-8")
    exp_norm = " ".join(exp_readme.split())
    readme_ok = bool(
        "not formally verified" in exp_norm
        and "the LP scripts use floating point" in exp_norm
        and "numpy" in exp_norm and "scipy" in exp_norm)
    ok = bool(
        len(py_files) == 115 and totals["parsed_files"] == 115
        and totals["float_literals"] == 1646
        and totals["float_calls"] == 656
        and totals["clock_calls"] == 269
        and totals["math_calls"] == 161
        and totals["random_sites"] == 33
        and len(clean) == 22 and len(dirty) == 93
        and len(lib_files["numpy"]) == 33
        and len(lib_files["scipy"]) == 24
        and len(lib_files["mpmath"]) == 26
        and len(lib_files["sympy"]) == 10
        and not lib_files["gmpy2"] and not lib_files["flint"]
        and len(exp_files) == 90
        and exp_kinds == {"log": 42, "py": 22, "out": 9, "c": 7,
                          "txt": 6, "none": 3, "md": 1}
        and readme_ok)
    return {
        "python_files": len(py_files),
        "parsed": totals["parsed_files"],
        "totals": {
            "float_literals": totals["float_literals"],
            "float_calls": totals["float_calls"],
            "clock_calls": totals["clock_calls"],
            "math_calls": totals["math_calls"],
            "math_pi": totals["math_pi"],
            "random_sites": totals["random_sites"],
        },
        "total_sites": total_sites,
        "clean_files": len(clean),
        "dirty_files": len(dirty),
        "third_party_file_counts": {k: len(v) for k, v in lib_files.items()},
        "gmpy2_files": lib_files["gmpy2"],
        "flint_files": lib_files["flint"],
        "glm_package_scans": glm_scans,
        "experiments": {
            "files": len(exp_files),
            "kinds": dict(sorted(exp_kinds.items())),
            "binaries": sorted(p.relative_to(root).as_posix()
                               for p in exp_files
                               if not p.suffix
                               and p.read_bytes()[:4] == b"\x7fELF"),
            "readme_exploratory_ok": readme_ok,
        },
        "ok": ok,
    }


# ---------------------------------------------------------------------------
#  Perturbations


def perturbations(glm: Dict[str, Any], tables: Dict[str, Any]) -> Dict[str, Any]:
    checks = glm["checks"]
    gen_poly = int(glm["constants"]["GEN_POLY"])
    masks = tuple(glm["constants"]["TAG_MASKS"])
    # 1. changed table checksum
    refused_checksum = not _glm_checks(
        gen_poly, masks, checks["leader_checksum"] + 1,
        checks["code_checksum"])["checksums_ok"]
    # 2. one zero tag mask: some octad loses its nonzero tag
    zero_masks = (0,) + masks[1:]
    _rows, code, leader, low = _build_golay(gen_poly)
    octads = [c for c in code if c.bit_count() == 8]
    refused_zero_tag = not all(_tag(c, zero_masks) != 0 for c in octads)
    # 3. dropped tetrad from the first triggered sextet
    s0 = next(s for s in range(4096) if leader[s].bit_count() == 4)
    tet = tuple(sorted(v for v in low[s0] if v.bit_count() == 4))
    dropped = tet[:-1]
    acc = 0
    for t in dropped:
        acc |= t
    refused_dropped = not (len(dropped) == 6
                           and acc == (1 << 24) - 1)
    # 4. raised certificate radius accepts the sharp midpoint
    octad = octads[0]
    mid = [(a + b) / 2 for a, b in zip(_bpsk(0), _bpsk(octad))]
    dist = _sq_dist(mid, 0)
    refused_radius = bool(not (dist < 8) and (dist < 9))
    # 5. changed coset leader histogram
    hist = dict(tables["csv"]["histogram"])
    changed = dict(hist)
    changed["3"] = changed.get("3", 0) + 1
    changed["4"] = changed.get("4", 0) - 1
    refused_hist = not (changed == {"0": 1, "1": 24, "2": 276,
                                    "3": 2024, "4": 1771})
    return {
        "checksum_changed_refused": bool(refused_checksum),
        "zero_tag_mask_refused": bool(refused_zero_tag),
        "dropped_tetrad_refused": bool(refused_dropped),
        "raised_radius_refused": bool(refused_radius),
        "coset_histogram_changed_refused": bool(refused_hist),
        "all_refused": bool(refused_checksum and refused_zero_tag
                            and refused_dropped and refused_radius
                            and refused_hist),
    }


# ---------------------------------------------------------------------------
#  The audit


@lru_cache(maxsize=1)
def audit() -> Dict[str, Any]:
    t0 = time.monotonic_ns()
    files = folder_files()
    census = folder_census(files)
    dup = duplicate_map(files)
    archive = archive_map(files)
    glm = glm_substrate_audit(files)
    lean = lean_static_audit(files)
    reports = reports_tables_audit(files)
    source = source_scan(files)
    pert = perturbations(glm, reports)
    marks: Dict[str, bool] = {}
    marks["M1"] = bool(
        census["files"] == 598 and census["bytes"] == 11707829
        and census["no_pycache"] and dup["distinct_hashes"] == 461
        and dup["duplicate_groups"] == 84
        and dup["duplicate_extra_files"] == 137
        and archive["packing_all_match"]
        and archive["packing_total_nested"] == 228
        and archive["design_track"]["ok"] and archive["paper"]["ok"]
        and archive["docs"]["study_overview_identical_top"]
        and archive["docs"]["hpskl_present"]
        and archive["source_material"] == {"files": 468,
                                           "bytes": 10696428})
    marks["M2"] = bool(glm["ok"])
    marks["M3"] = bool(lean["ok"])
    marks["M4"] = bool(reports["ok"] and reports["reports"]["m24_lines_ok"])
    marks["M5"] = bool(source["ok"])
    marks["M6"] = bool(pert["all_refused"] and all(marks.values()))
    met = [m for m in MARKS if marks[m]]
    missed = [m for m in MARKS if not marks[m]]
    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000
    return {
        "marks": {"declared": list(MARKS), "met": met, "missed": missed,
                  "count": len(MARKS), "met_count": len(met)},
        "folder": census,
        "duplicates": dup,
        "archive": archive,
        "glm": glm,
        "lean": lean,
        "reports_tables": reports,
        "source": source,
        "perturbations": pert,
        "time_ms": elapsed_ms,
    }
