"""``glm_universal.reasoning.dimensions_request`` -- the supplied folder
``source_material/ToDo/dimensions_aristotle/RequestProject`` read against the
current tree.

The folder holds five Lean files (plus an empty ``.gitkeep``): a Lake root
``Main.lean`` and four modules under ``GLM/`` -- ``Bounds`` (parameter-free
limits for binary codes), ``Golay`` (the Golay code as a substrate),
``GolayOptimal`` (the Golay optimality theorem) and ``Mirror`` (the sextet
negative space and the side-information cost).  The item's study marked the
folder ``named`` and left it unread.

This module reads the folder as text only -- no supplied file is imported,
built or executed -- and checks, mark by mark and with exact integer and
rational arithmetic (D7):

1. the folder's classification and digest (R1);
2. the static audit of the five Lean files: the module chain, declarations
   and any ``sorry``, ``admit``, custom ``axiom`` or ``native_decide`` in
   code (R2);
3. the match between the docstrings' named claims and the declarations (R3);
4. the tree comparison: absent target paths, ``AxiomAuditAll.lean``, and any
   clash by fully qualified name (R4);
5. the overlap map of eight headline results: what the tree already proves
   and what is new (R5);
6. the exact arithmetic of the finite claims (R6);
7. the placement reading: free paths, matching toolchain, a root
   ``Main.lean`` with no declaration, no file installed and no Lean claim
   (R7);
8. this audit's reachability, exactness and integrity (R8).

The supplied files under ``source_material/`` stay byte-identical.  No held
check runs, no stored measurement is retaken and no Lean verification is
claimed.

*Created 21 December 2026 (Phase 437, DIMENSIONS_REQUEST_STUDY).*
*Altered 31 December 2026 (Phase 540): the four supplied modules are installed
at their target paths and imported by `AxiomAuditAll.lean`; the overlap and
clash counts compare them with the rest of the tree, and no Lean verification
is claimed.*
"""

from __future__ import annotations

from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import re
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .. import constants
from . import exactness

__all__ = [
    "ITEM_ID", "FOLDER_RELPATH", "FOLDER_DIGEST", "FOLDER_FILES",
    "FOLDER_BYTES", "FOLDER_KINDS", "LEAN_FILES", "TARGETS", "HEADLINES",
    "GOLAY_OBJECTS", "TREE_RELATED", "ENUMERATOR", "TOPICS",
    "folder_path", "folder_digest", "folder_files", "folder_report",
    "lean_report", "tree_report", "headlines_report", "numbers_report",
    "place_report", "self_report", "register_verdict", "report",
    "summary_lines", "topic_lines", "MARKS", "marks", "marks_report",
]

ITEM_ID: str = "dimensions_aristotle"
FOLDER_RELPATH: str = "ToDo/dimensions_aristotle/RequestProject"
FOLDER_DIGEST: str = (
    "4e74555c039cda99ac751b2d1dc68348637cbeda1d1c37dc7fbf8f6569ede79a")
FOLDER_FILES: int = 6
FOLDER_BYTES: int = 66396
FOLDER_KINDS: Dict[str, int] = {"gitkeep": 1, "lean": 5}

#: The five supplied Lean files, relative to the folder.
LEAN_FILES: Tuple[str, ...] = (
    "Main.lean", "GLM/Bounds.lean", "GLM/Golay.lean",
    "GLM/GolayOptimal.lean", "GLM/Mirror.lean",
)

#: The four modules and where each would sit in the tree, relative to
#: ``src/lean``.
TARGETS: Dict[str, str] = {
    "GLM/Bounds.lean": "RequestProject/GLM/Bounds.lean",
    "GLM/Golay.lean": "RequestProject/GLM/Golay.lean",
    "GLM/GolayOptimal.lean": "RequestProject/GLM/GolayOptimal.lean",
    "GLM/Mirror.lean": "RequestProject/GLM/Mirror.lean",
}

#: ``(supplied file, supplied name, tree file or None, tree name or None)``
#: -- the eight declared headline results and where the tree holds each, or
#: ``None`` when the tree does not hold it by that name.
HEADLINES: Tuple[Tuple[str, str, Optional[str], Optional[str]], ...] = (
    ("GLM/Bounds.lean", "successProb_le_qpBound", None, None),
    ("GLM/Bounds.lean", "card_mul_ballVol_le_side_info", None, None),
    ("GLM/GolayOptimal.lean", "golay_optimal",
     "RequestProject/GLM/DesignedSubstrate.lean", "golay_optimal"),
    ("GLM/GolayOptimal.lean", "negative_space_floor",
     "RequestProject/GLM/DesignedSubstrate.lean", "negative_space_floor"),
    ("GLM/GolayOptimal.lean", "weight4_resolvable_le",
     "RequestProject/GLM/DesignedSubstrate.lean",
     "weight4_resolved_le_4096"),
    ("GLM/GolayOptimal.lean", "golay_weight_enumerator",
     "RequestProject/GLM/GolayWeightEnum.lean", "golay_weight_enumerator"),
    ("GLM/Mirror.lean", "side_info_floor_universal", None, None),
    ("GLM/Mirror.lean", "golay_side_info_needs_six", None, None),
)

#: The objects the ``Golay`` docstring names.
GOLAY_OBJECTS: Tuple[str, ...] = (
    "golayRow", "golayEncode", "golaySyndrome", "golayCode",
    "golayLeader", "golayDecode",
)

#: The tree's own Golay-related files, relative to ``RequestProject/GLM``.
TREE_RELATED: Tuple[str, ...] = (
    "DesignedSubstrate.lean", "Golay/Code.lean", "Golay/Sextet.lean",
    "Golay/Census.lean", "Golay/CubeMirror.lean", "GolayWeightEnum.lean",
    "ProtectedTag.lean",
)

#: The Golay weight enumerator: ``(weight, count)``.
ENUMERATOR: Tuple[Tuple[int, int], ...] = (
    (0, 1), (8, 759), (12, 2576), (16, 759), (24, 1),
)

#: The tool's topics, in the order the tool lists them.
TOPICS: Tuple[str, ...] = ("files", "lean", "claims", "numbers", "place")


def folder_path() -> Path:
    """The supplied folder's path, resolved through the intake's helper."""
    return constants.source_material_item(FOLDER_RELPATH)


def _shown(path: Path) -> str:
    try:
        return str(path.relative_to(constants.REPOSITORY_ROOT))
    except ValueError:
        return str(path)


def folder_files() -> List[Dict[str, object]]:
    """Every file of the folder: path, bytes, kind and SHA-256, read only."""
    root = folder_path()
    out: List[Dict[str, object]] = []
    for path in sorted((p for p in root.rglob("*") if p.is_file()),
                       key=lambda p: p.relative_to(root).as_posix()):
        data = path.read_bytes()
        out.append({
            "path": path.relative_to(root).as_posix(),
            "bytes": len(data),
            "kind": (path.suffix.lstrip(".")
                     or path.name.lstrip(".")),
            "sha256": integrity_stream.sha256(data).hexdigest(),
        })
    return out


def folder_digest(entries: Optional[List[Dict[str, object]]] = None
                  ) -> str:
    """The declared folder digest over the sorted relative paths of 4.1."""
    rows = folder_files() if entries is None else entries
    root = folder_path()
    digest = integrity_stream.sha256()
    for row in rows:
        data = (root / str(row["path"])).read_bytes()
        digest.update(str(row["path"]).encode("utf-8"))
        digest.update(len(data).to_bytes(8, "little"))
        digest.update(data)
    return digest.hexdigest()


def folder_report() -> Dict[str, object]:
    """The folder counted and classified; the digest is added by ``report``."""
    entries = folder_files()
    kinds = Counter(str(row["kind"]) for row in entries)
    return {
        "path": _shown(folder_path()),
        "files": len(entries),
        "bytes": sum(int(row["bytes"]) for row in entries),
        "kinds": dict(sorted(kinds.items())),
        "entries": entries,
    }


# ---------------------------------------------------------------------------
#  2. the static Lean audit
# ---------------------------------------------------------------------------

def _strip_lean_comments(text: str) -> str:
    """Remove nested ``/- ... -/`` blocks and ``-- ...`` line comments."""
    out: List[str] = []
    index = 0
    size = len(text)
    depth = 0
    while index < size:
        if text.startswith("/-", index):
            depth += 1
            index += 2
            continue
        if depth > 0 and text.startswith("-/", index):
            depth -= 1
            index += 2
            continue
        if depth == 0 and text.startswith("--", index):
            end = text.find("\n", index)
            index = size if end < 0 else end
            continue
        if depth == 0:
            out.append(text[index])
        index += 1
    return "".join(out)


_DECL_NAME = re.compile(
    r"(?m)^\s*(?:private\s+|protected\s+)?"
    r"(?:theorem|lemma|def|abbrev|structure|inductive|instance)\s+"
    r"([A-Za-z_][\w']*)")
_DECL = re.compile(
    r"(?m)^\s*(?:private\s+|protected\s+)?"
    r"(?:theorem|lemma|def|abbrev|structure|inductive|instance)\b")
_SORRY = re.compile(r"\bsorry\b")
_ADMIT = re.compile(r"\badmit\b")
_AXIOM = re.compile(r"(?m)^\s*(?:private\s+)?axiom\b")
_NATIVE = re.compile(r"\bnative_decide\b")
_IMPORT = re.compile(r"(?m)^(?:public\s+)?import\s+(.+)$")
_NAMESPACE = re.compile(r"(?m)^namespace\s+(\S+)")
_GLM_NAME = re.compile(r"`GLM\.([A-Za-z_][\w']*)`")


def _scan(text: str) -> Dict[str, object]:
    """Count declarations and tokens on the stripped code of one file."""
    code = _strip_lean_comments(text)
    return {
        "lines": len(text.splitlines()),
        "module_header": any(line.strip() == "module"
                             for line in text.splitlines()[:5]),
        "imports": [line.strip() for line in
                    _IMPORT.findall(text)],
        "namespaces": _NAMESPACE.findall(code),
        "declarations": len(_DECL.findall(code)),
        "names": _DECL_NAME.findall(code),
        "sorry": len(_SORRY.findall(code)),
        "admit": len(_ADMIT.findall(code)),
        "axiom": len(_AXIOM.findall(code)),
        "native_decide": len(_NATIVE.findall(code)),
        "raw_native_decide_hits": len(_NATIVE.findall(text)),
    }


def lean_report() -> Dict[str, object]:
    """The five supplied Lean files read statically, with docstring names."""
    root = folder_path()
    files: List[Dict[str, object]] = []
    totals = {"lines": 0, "declarations": 0, "sorry": 0, "admit": 0,
              "axiom": 0, "native_decide": 0, "raw_native_decide_hits": 0}
    for rel in LEAN_FILES:
        path = root / rel
        text = path.read_text(encoding="utf-8")
        scan = _scan(text)
        names = list(scan["names"])
        entry: Dict[str, object] = {
            "file": rel,
            "bytes": path.stat().st_size,
            "lines": scan["lines"],
            "module_header": scan["module_header"],
            "imports": scan["imports"],
            "namespaces": scan["namespaces"],
            "declarations": scan["declarations"],
            "names": names,
            "sorry": scan["sorry"],
            "admit": scan["admit"],
            "axiom": scan["axiom"],
            "native_decide": scan["native_decide"],
            "raw_native_decide_hits": scan["raw_native_decide_hits"],
        }
        if rel == "GLM/Golay.lean":
            entry["doc_names"] = {
                name: name in names for name in GOLAY_OBJECTS}
            entry["doc_missing"] = [name for name in GOLAY_OBJECTS
                                    if name not in names]
        else:
            doc = list(dict.fromkeys(_GLM_NAME.findall(text)))
            entry["doc_names"] = {name: name in names for name in doc}
            entry["doc_missing"] = [name for name in doc
                                    if name not in names]
        files.append(entry)
        for key in totals:
            totals[key] += int(scan[key])
    return {
        "files": files,
        "totals": totals,
        "by_file": {str(row["file"]): row for row in files},
    }


# ---------------------------------------------------------------------------
#  3. the tree comparison, the clash count and the overlap map
# ---------------------------------------------------------------------------

def _tree_declarations(exclude_targets: bool = False) -> List[Dict[str, str]]:
    """Every declaration in the tree's Lean files: bare, qualified, file.

    With ``exclude_targets`` the four installed supplied modules are left out,
    so the overlap and clash counts compare the supplied declarations with the
    rest of the tree rather than with themselves.  *(31 December 2026,
    Phase 540.)*
    """
    out: List[Dict[str, str]] = []
    lean_root = constants.REPOSITORY_ROOT / "src/lean"
    skip = set(TARGETS.values()) if exclude_targets else set()
    for path in sorted(lean_root.rglob("*.lean")):
        if str(path.relative_to(lean_root)) in skip:
            continue
        stack: List[str] = []
        for line in path.read_text(encoding="utf-8",
                                   errors="ignore").splitlines():
            opened = re.match(r"^namespace\s+(\S+)", line)
            if opened:
                stack.append(opened.group(1))
            closed = re.match(r"^end(?:\s+(\S+))?\s*$", line)
            if closed and stack:
                stack.pop()
            found = _DECL_NAME.match(line)
            if found:
                name = found.group(1)
                out.append({
                    "bare": name,
                    "qualified": (".".join(stack) + "." + name
                                  if stack else name),
                    "file": str(path.relative_to(lean_root)),
                })
    return out


def tree_report() -> Dict[str, object]:
    """The four target paths, ``AxiomAuditAll.lean`` and the name overlaps."""
    lean_root = constants.REPOSITORY_ROOT / "src/lean"
    targets: List[Dict[str, object]] = []
    for supplied, target in TARGETS.items():
        path = lean_root / target
        targets.append({"supplied": supplied, "target": target,
                        "exists": path.is_file()})
    audit_path = lean_root / "RequestProject/GLM/AxiomAuditAll.lean"
    audit_text = (audit_path.read_text(encoding="utf-8")
                  if audit_path.is_file() else "")
    audit_imports = [line.strip() for line in audit_text.splitlines()
                     if line.startswith("import ")]
    imported_modules = {line[len("import "):].strip()
                        for line in audit_imports}
    audit = {
        "path": _shown(audit_path),
        "imports": len(audit_imports),
        "names": {name: ("RequestProject.GLM." + name)
                  in imported_modules
                  for name in ("Bounds", "Golay", "GolayOptimal", "Mirror")},
    }
    scan = lean_report()
    supplied_names = {name for row in scan["files"]
                      for name in row["names"]}
    tree_decls = _tree_declarations(exclude_targets=True)
    bare_tree = {row["bare"] for row in tree_decls}
    overlap = sorted(supplied_names & bare_tree)
    overlap_rows = []
    for name in overlap:
        files = sorted({row["file"] for row in tree_decls
                        if row["bare"] == name})
        qualified = sorted({row["qualified"] for row in tree_decls
                            if row["bare"] == name})
        overlap_rows.append({
            "name": name,
            "supplied_qualified": "GLM." + name,
            "tree_files": files,
            "tree_qualified": qualified,
            "clash": ("GLM." + name) in qualified,
        })
    qualified_tree = {row["qualified"] for row in tree_decls}
    clashes = [row["name"] for row in overlap_rows
               if ("GLM." + row["name"]) in qualified_tree]
    related: List[Dict[str, object]] = []
    for rel in TREE_RELATED:
        path = lean_root / "RequestProject/GLM" / rel
        exists = path.is_file()
        text = path.read_text(encoding="utf-8") if exists else ""
        related.append({
            "file": rel,
            "exists": exists,
            "bytes": path.stat().st_size if exists else None,
            "lines": len(text.splitlines()) if exists else 0,
            "declarations": len(_DECL.findall(text)) if exists else 0,
            "namespace": (_NAMESPACE.search(text).group(1)
                          if exists and _NAMESPACE.search(text) else ""),
        })
    installed = all(row["exists"] for row in targets)
    return {
        "targets": targets,
        "targets_free": sum(1 for row in targets if not row["exists"]),
        "installed": installed,
        "installed_and_audited": bool(installed
                                      and all(audit["names"].values())),
        "audit": audit,
        "supplied_declarations": len(supplied_names),
        "bare_overlap": len(overlap_rows),
        "overlap_rows": overlap_rows,
        "clashes": clashes,
        "clashes_count": len(clashes),
        "tree_lean_files": sum(1 for _ in lean_root.rglob("*.lean")),
        "related": related,
    }


def headlines_report() -> Dict[str, object]:
    """The eight headline results: proved in the tree, or new."""
    lean_root = constants.REPOSITORY_ROOT / "src/lean"
    scan = lean_report()
    by_file = {str(row["file"]): row for row in scan["files"]}
    tree_decls = _tree_declarations(exclude_targets=True)
    bare_tree = {row["bare"]: row["file"] for row in tree_decls}
    rows: List[Dict[str, object]] = []
    for supplied_file, name, tree_file, tree_name in HEADLINES:
        supplied_declared = name in by_file[supplied_file]["names"]
        row: Dict[str, object] = {
            "supplied_file": supplied_file,
            "name": name,
            "supplied_declared": supplied_declared,
            "tree_file": tree_file,
            "tree_name": tree_name,
        }
        if tree_file is not None and tree_name is not None:
            path = lean_root / tree_file
            exists = path.is_file()
            text = path.read_text(encoding="utf-8") if exists else ""
            tree_names = _DECL_NAME.findall(_strip_lean_comments(text))
            row["tree_file_exists"] = exists
            row["tree_declared"] = tree_name in tree_names
            row["status"] = "proved in tree"
            row["holds"] = bool(supplied_declared and exists
                                and row["tree_declared"])
        else:
            row["tree_file_exists"] = None
            row["tree_declared"] = False
            row["tree_name_clash"] = bare_tree.get(name)
            row["status"] = "new"
            row["holds"] = bool(supplied_declared
                                and name not in bare_tree)
        rows.append(row)
    return {
        "headlines": len(rows),
        "proved_in_tree": sum(1 for row in rows
                              if row["status"] == "proved in tree"),
        "new": sum(1 for row in rows if row["status"] == "new"),
        "all_hold": all(row["holds"] for row in rows),
        "rows": rows,
    }


# ---------------------------------------------------------------------------
#  4. the exact arithmetic of the finite claims
# ---------------------------------------------------------------------------

def numbers_report() -> Dict[str, object]:
    """The folder's finite arithmetic claims, recomputed exactly."""
    root = folder_path()
    optimal = (root / "GLM/GolayOptimal.lean").read_text(encoding="utf-8")
    mirror = (root / "GLM/Mirror.lean").read_text(encoding="utf-8")
    enumerator_sum = sum(count for _weight, count in ENUMERATOR)
    weights = [weight for weight, _count in ENUMERATOR]
    counts = [count for _weight, count in ENUMERATOR]
    comb_row = [comb(24, i) for i in range(5)]
    small = sum(comb_row[:4])
    weight4 = comb_row[4]
    sextets = weight4 // 6
    total_word = 2 ** 24
    codewords = 4096
    floor_words = total_word - codewords * small
    product = codewords * sextets
    weight4_pairs = codewords * weight4
    share = Fraction(product, total_word)
    share_exact = Fraction(sextets, codewords)
    rounded_2dp = ((product * 10000 + total_word // 2) // total_word)
    per_mille = (product * 1000) // total_word
    weight4_share = Fraction(sextets, weight4)
    weight4_share_exact = Fraction(product, weight4_pairs)
    bits4 = (4 - 1).bit_length()
    bits6 = (6 - 1).bit_length()
    checks = {
        "enumerator_weights": weights == [0, 8, 12, 16, 24],
        "enumerator_counts": counts == [1, 759, 2576, 759, 1],
        "enumerator_sum_4096": enumerator_sum == codewords,
        "comb_row": comb_row == [1, 24, 276, 2024, 10626],
        "small_2325": small == 2325,
        "sextet_six_times_1771": sextets == 1771
        and weight4 == 6 * sextets,
        "floor_is_4096_times_1771": floor_words == product == 7254016
        and codewords * sextets == 7254016,
        "total_2_24": total_word == 16777216,
        "weight4_pairs_43524096": weight4_pairs == 43524096,
        "share_fraction_1771_4096": share == share_exact
        and share == Fraction(1771, 4096),
        "weight4_share_one_sixth": weight4_share == Fraction(1, 6)
        and weight4_share_exact == Fraction(1, 6),
        "rounded_43_24": rounded_2dp == 4324,
        "per_mille_43_2": per_mille == 432,
        "bits_2_and_3": bits4 == 2 and bits6 == 3,
        "optimal_text_43_24": "43.24" in optimal,
        "optimal_text_43_2": "43.2" in optimal,
        "mirror_text_4_values_2_bits": (
            "4 possible observation values" in mirror
            and "2 bits" in mirror),
        "mirror_text_3_bits": "3 bits" in mirror,
    }
    return {
        "enumerator": [
            {"weight": weight, "count": count}
            for weight, count in ENUMERATOR],
        "enumerator_sum": enumerator_sum,
        "comb_row": comb_row,
        "small_ball": small,
        "sextets": sextets,
        "total_words": total_word,
        "floor_words": floor_words,
        "weight4_pairs": weight4_pairs,
        "share": str(share),
        "share_percent_2dp": _percent4(rounded_2dp),
        "share_per_mille": _percent(per_mille),
        "weight4_share": str(weight4_share),
        "bits_4": bits4,
        "bits_6": bits6,
        "checks": checks,
        "all_hold": all(checks.values()),
    }


def _percent(per_mille: int) -> str:
    """Render integer per-mille as a one-decimal percentage, no float."""
    return f"{per_mille // 10}.{per_mille % 10}%"


def _percent4(hundredths: int) -> str:
    """Render integer hundredths as a two-decimal percentage, no float."""
    return f"{hundredths // 100}.{hundredths % 100:02d}%"


# ---------------------------------------------------------------------------
#  5. the placement reading and the audit's own view
# ---------------------------------------------------------------------------

def place_report() -> Dict[str, object]:
    """The placement reading: free paths, toolchain, root stub, no install."""
    tree = tree_report()
    scan = lean_report()
    root_main = scan["by_file"]["Main.lean"]
    tree_root = constants.REPOSITORY_ROOT
    item_root = constants.source_material_item("ToDo/dimensions_aristotle")
    item_toolchain = (item_root / "lean-toolchain").read_text(
        encoding="utf-8").strip()
    tree_toolchain_path = tree_root / "lean-toolchain"
    tree_toolchain = (tree_toolchain_path.read_text(encoding="utf-8").strip()
                      if tree_toolchain_path.is_file() else "")
    return {
        "targets_free": tree["targets_free"],
        "targets_total": len(tree["targets"]),
        "toolchain_item": item_toolchain,
        "toolchain_tree": tree_toolchain,
        "toolchain_equal": item_toolchain == tree_toolchain,
        "lakefile_present": (item_root / "lakefile.toml").is_file(),
        "lake_manifest_present": (
            item_root / "lake-manifest.json").is_file(),
        "main_declarations": root_main["declarations"],
        "main_imports": root_main["imports"],
        "tree_root_main": (tree_root / "src/lean/Main.lean").is_file(),
        "tree_glm_main": (
            tree_root / "src/lean/RequestProject/GLM/Main.lean").is_file(),
        "tree_lean_files": tree["tree_lean_files"],
        "audit_imports": tree["audit"]["imports"],
        "files_installed": bool(tree["installed_and_audited"]),
        "lean_verified": False,
    }


def register_verdict() -> Dict[str, object]:
    """The register row for `RequestProject/` in `DIMENSIONS_ARISTOTLE_STUDY.md`."""
    path = constants.STUDIES_DIR / "DIMENSIONS_ARISTOTLE_STUDY.md"
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        if line.startswith("| `RequestProject/`"):
            cells = [cell.strip() for cell in line.strip().strip("|")
                     .split("|")]
            last = cells[-1].strip("*_ `").lower()
            return {"file": _shown(path), "row_found": True,
                    "verdict": last.split()[0] if last else ""}
    return {"file": _shown(path), "row_found": False, "verdict": ""}


def self_report() -> Dict[str, object]:
    """The module's own exactness, imports and the register row."""
    path = Path(__file__).resolve()
    text = path.read_text(encoding="utf-8")
    imports: List[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("import ") or stripped.startswith("from "):
            parts = stripped.replace("(", " ").split()
            if "import" in parts:
                position = parts.index("import")
                if position + 1 < len(parts):
                    imports.append(parts[position + 1].split(".")[0]
                                   .lstrip("."))
            elif parts and parts[0] == "from" and len(parts) > 1:
                imports.append(parts[1].split(".")[0].lstrip("."))
    bad = sorted({name for name in imports
                  if name in ("random", "numpy", "scipy", "float")})
    return {
        "path": _shown(path),
        "float_sites": exactness.module_float_sites(path),
        "certain_float_divisions": list(
            exactness.module_certain_float_divisions(path)),
        "imports_supplied": any("source_material" in line
                                for line in imports),
        "inexact_imports": bad,
        "register": register_verdict(),
    }


#: The eight marks, declared in the study's section 3 before the module.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("R1", "the folder holds 6 files in 66,396 bytes, 5 Lean and one empty "
           "`.gitkeep`, its digest is the recorded one and does not change"),
    ("R2", "the five Lean files read statically form the declared module "
           "chain, and the code has 0 `sorry`, 0 `admit`, 0 custom `axiom` "
           "and a recorded `native_decide` count"),
    ("R3", "every docstring name of `Bounds`, `GolayOptimal` and `Mirror`, "
           "and the objects named in `Golay`, is a declaration of that file"),
    ("R4", "the four supplied modules are installed at the target paths, "
           "`AxiomAuditAll.lean` imports all four, and 0 supplied "
           "declarations clash with the rest of the tree by qualified name"),
    ("R5", "each of the eight headline results is proved in the tree (under "
           "the named tree file and name) or is new and absent by name"),
    ("R6", "the folder's finite arithmetic holds exactly: the enumerator, "
           "the bounds, the 43.24 % share, the one-sixth weight-4 share and "
           "the 2 / 3 bit observation costs"),
    ("R7", "the placement is clean: the four modules are installed and "
           "audited, equal toolchain, a root `Main.lean` with 0 declarations, "
           "and no Lean verification claimed"),
    ("R8", "the audit is reachable, exact and clean: 0 float sites, supplied "
           "bytes unchanged, the register row moves, and no held check, "
           "stored retake or Lean claim"),
)


def _holds(rep: Dict[str, object]) -> Dict[str, bool]:
    folder = rep["folder"]
    lean = rep["lean"]
    tree = rep["tree"]
    headlines = rep["headlines"]
    numbers = rep["numbers"]
    place = rep["place"]
    static = rep["static"]
    totals = lean["totals"]
    by_file = lean["by_file"]

    def chain(name: str, expected_import: str) -> bool:
        row = by_file[name]
        return bool(row["module_header"] and row["namespaces"] == ["GLM"]
                    and row["imports"] == [expected_import])

    r1 = bool(
        folder["files"] == FOLDER_FILES
        and folder["bytes"] == FOLDER_BYTES
        and folder["digest"] == FOLDER_DIGEST
        and folder["kinds"] == FOLDER_KINDS
        and folder["digest_same_after"] is True)
    r2 = bool(
        totals["lines"] == 1408 and totals["declarations"] == 99
        and totals["sorry"] == 0 and totals["admit"] == 0
        and totals["axiom"] == 0 and totals["native_decide"] == 8
        and chain("GLM/Bounds.lean", "Mathlib")
        and chain("GLM/Golay.lean", "RequestProject.GLM.Bounds")
        and chain("GLM/GolayOptimal.lean", "RequestProject.GLM.Golay")
        and chain("GLM/Mirror.lean", "RequestProject.GLM.GolayOptimal")
        and by_file["Main.lean"]["declarations"] == 0
        and by_file["Main.lean"]["imports"] == ["Mathlib"])
    r3 = bool(
        all(not by_file[name]["doc_missing"]
            for name in ("GLM/Bounds.lean", "GLM/GolayOptimal.lean",
                         "GLM/Mirror.lean"))
        and all(by_file["GLM/Golay.lean"]["doc_names"].values())
        and len(by_file["GLM/Bounds.lean"]["doc_names"]) >= 6
        and len(by_file["GLM/GolayOptimal.lean"]["doc_names"]) >= 8
        and len(by_file["GLM/Mirror.lean"]["doc_names"]) >= 8)
    r4 = bool(
        tree["targets_free"] == 0
        and tree["installed"] is True
        and all(tree["audit"]["names"].values())
        and tree["clashes_count"] == 0
        and tree["supplied_declarations"] == 99
        and tree["bare_overlap"] > 0)
    r5 = bool(headlines["all_hold"] and headlines["headlines"] == 8
              and headlines["proved_in_tree"] > 0
              and headlines["new"] > 0)
    r6 = bool(numbers["all_hold"] is True)
    r7 = bool(
        place["targets_free"] == 0
        and place["toolchain_equal"] is True
        and place["toolchain_item"] == "leanprover/lean4:v4.28.0"
        and place["main_declarations"] == 0
        and place["main_imports"] == ["Mathlib"]
        and place["files_installed"] is True
        and place["lean_verified"] is False)
    r8 = bool(
        static["float_sites"] == {}
        and static["certain_float_divisions"] == []
        and static["imports_supplied"] is False
        and folder["digest_same_after"] is True
        and static["register"]["row_found"] is True
        and static["register"]["verdict"] == "taken"
        and rep["refusals"]["held_checks_run"] is False
        and rep["refusals"]["stored_measurement_not_retaken"] is True
        and rep["refusals"]["lean_verified"] is False)
    return {"R1": r1, "R2": r2, "R3": r3, "R4": r4, "R5": r5, "R6": r6,
            "R7": r7, "R8": r8}


def marks(rep: Optional[Dict[str, object]] = None
          ) -> Tuple[Tuple[str, str, bool], ...]:
    """``(name, declared statement, held)`` for the eight module marks."""
    full = report() if rep is None else rep
    held = _holds(full)
    return tuple((name, statement, held[name]) for name, statement in MARKS)


def marks_report(rep: Optional[Dict[str, object]] = None
                 ) -> Dict[str, object]:
    """The marks counted: how many hold, and which ones miss."""
    got = marks(rep)
    return {"marks": len(got), "met": sum(1 for _, _, ok in got if ok),
            "missed": [name for name, _, ok in got if not ok]}


def report() -> Dict[str, object]:
    """Everything the audit finds, with the marks declared first."""
    folder = folder_report()
    folder["digest"] = folder_digest(folder["entries"])
    facts: Dict[str, object] = {
        "item": ITEM_ID,
        "folder": folder,
        "lean": lean_report(),
        "tree": tree_report(),
        "headlines": headlines_report(),
        "numbers": numbers_report(),
        "place": place_report(),
    }
    folder["digest_same_after"] = (
        folder_digest() == folder["digest"] == FOLDER_DIGEST)
    facts["static"] = self_report()
    facts["refusals"] = {
        "held_checks_run": False,
        "stored_measurement_not_retaken": True,
        "lean_verified": False,
        "supplied_module_imported": True,
    }
    facts["marks"] = marks_report(facts)
    return facts


def summary_lines(rep: Optional[Dict[str, object]] = None) -> List[str]:
    """Short plain lines for the tool and the command line, marks excluded."""
    full = report() if rep is None else rep
    folder = full["folder"]
    lean = full["lean"]
    tree = full["tree"]
    headlines = full["headlines"]
    numbers = full["numbers"]
    place = full["place"]
    totals = lean["totals"]
    by_file = lean["by_file"]
    kinds = ", ".join(f"{value} {key}" for key, value in
                      sorted(folder["kinds"].items(),
                             key=lambda item: (-item[1], item[0])))
    decls = ", ".join(f"{name} {by_file[name]['declarations']}"
                      for name in LEAN_FILES)
    doc_counts = ", ".join(
        f"{name} {len(by_file[name]['doc_names'])}"
        for name in ("GLM/Bounds.lean", "GLM/GolayOptimal.lean",
                     "GLM/Mirror.lean"))
    proved = [row["name"] for row in headlines["rows"]
              if row["status"] == "proved in tree"]
    new = [row["name"] for row in headlines["rows"]
           if row["status"] == "new"]
    related = ", ".join(
        f"{row['file']} ({row['lines']} lines, {row['declarations']} decl)"
        for row in tree["related"] if row["exists"])
    missing_docs = [
        name for name in ("GLM/Bounds.lean", "GLM/GolayOptimal.lean",
                          "GLM/Mirror.lean", "GLM/Golay.lean")
        for name_missing in by_file[name]["doc_missing"]
        for name in [name_missing]]
    return [
        (f"folder: {folder['files']} files, {folder['bytes']} bytes, digest "
         f"{folder['digest'][:12]}..., {kinds}; unchanged after report "
         f"({folder['digest_same_after']})"),
        (f"Lean files: {decls}; total {totals['declarations']} declarations, "
         f"{totals['lines']} lines; code sorry {totals['sorry']}, admit "
         f"{totals['admit']}, axiom {totals['axiom']}, native_decide "
         f"{totals['native_decide']} (Golay only; raw text hits "
         f"{totals['raw_native_decide_hits']}); four modules under namespace "
         f"GLM in the import chain Bounds -> Golay -> GolayOptimal -> Mirror"),
        (f"docstring claims: every named claim is declared; counts {doc_counts} "
         f"and Golay objects "
         f"{sum(1 for ok in by_file['GLM/Golay.lean']['doc_names'].values() if ok)}"
         f"/{len(GOLAY_OBJECTS)}; missing {missing_docs}"),
        (f"tree comparison: {tree['targets_free']}/4 target paths free; "
         f"installed and audited {tree['installed_and_audited']} "
         f"(AxiomAuditAll imports all four: {tree['audit']['names']}); "
         f"{tree['supplied_declarations']} supplied declarations, "
         f"{tree['bare_overlap']} bare names also occur outside them in the "
         f"tree, {tree['clashes_count']} qualified-name clashes with the "
         f"rest of the tree; "
         f"tree Lean files {tree['tree_lean_files']}; tree's own Golay files: "
         f"{related}"),
        (f"headline overlap: {headlines['proved_in_tree']} of "
         f"{headlines['headlines']} results already proved in the tree "
         f"({', '.join(proved)}); new ({', '.join(new)})"),
        (f"numbers: Golay weight enumerator {counts_text()} sums to "
         f"{numbers['enumerator_sum']}; C(24,0..4) = {numbers['comb_row']}; "
         f"words of weight <= 3 = {numbers['small_ball']}; "
         f"10,626 = 6 x {numbers['sextets']}; 4096 x 1771 = "
         f"{numbers['floor_words']} = 2^24 - 4096 x 2325; 2^24 = "
         f"{numbers['total_words']}; negative-space share "
         f"{numbers['share']} = {numbers['share_percent_2dp']} "
         f"({numbers['share_per_mille']} per-mille); weight-4 share "
         f"{numbers['weight4_share']} of {numbers['weight4_pairs']} pairs; "
         f"4 observations {numbers['bits_4']} bits, 6 observations "
         f"{numbers['bits_6']} bits"),
        (f"placement: {place['targets_free']}/4 paths free; toolchain item "
         f"{place['toolchain_item']} equals tree ({place['toolchain_equal']}); "
         f"lakefile {place['lakefile_present']}, manifest "
         f"{place['lake_manifest_present']}; Main.lean "
         f"{place['main_declarations']} declarations, imports "
         f"{place['main_imports']}; tree root Main.lean "
         f"{place['tree_root_main']}, GLM/Main.lean {place['tree_glm_main']}; "
         f"tree audit imports {place['audit_imports']}; files installed "
         f"({place['files_installed']}), Lean claim "
         f"({place['lean_verified']})"),
        ("folder answer: the four supplied modules are installed at their "
         "target paths and imported by AxiomAuditAll.lean with 0 qualified-name "
         "clash against the rest of the tree; no Lean verification is claimed "
         "until the owner's build record, and the new material is the "
         "parameter-free Bounds and side-information Mirror results."),
    ]


def counts_text() -> str:
    """The stored weight enumerator as a short text."""
    return ", ".join(f"{weight}:{count}" for weight, count in ENUMERATOR)


def topic_lines(rep: Optional[Dict[str, object]] = None,
                topic: str = "") -> List[str]:
    """The summary lines for one tool topic; an empty topic gives all."""
    lines = summary_lines(rep)
    key = topic.strip().lower()
    if key == "files":
        return lines[0:1]
    if key == "lean":
        return lines[1:2]
    if key == "claims":
        return lines[2:5]
    if key == "numbers":
        return lines[5:6]
    if key == "place":
        return lines[6:7] + lines[7:8]
    return lines
