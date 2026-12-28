"""Folder ``radix_grid_pure_int/`` of ``exact_arithmetic_study``, audited exactly.

Reads the supplied folder read-only: a 256 by 256 base-10 exactness grid, its
pure-integer generator, three presentation formats, four figures and two notes.
Every cell is re-derived with integers only: gcd reduction, exactness by
factors 2 and 5, the remainder ``(n' * 10^12) mod d'``, floor intensity,
hex colour and the binary weight of the remainder.  CSV, HTML and XLSX records
are compared cell for cell with the re-derived grid.  PNG pixels, workbook
visual formatting and timestamps, the absent yellow endpoint, qualitative
entropy wording and the squares-packing application are refused.  No supplied
Python module is imported, no supplied script is run and no supplied byte is
changed.

Marks F1-F8 are declared in ``studies/RADIX_GRID_STUDY.md`` before this
module exists.  The result is reached by ``tool radix grid`` and
``tools radix-grid``.

*Created 21 December 2026 (Phase 425).*
"""
from __future__ import annotations

import ast
import csv
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
import re
import zipfile
from collections import Counter
from functools import lru_cache
from math import gcd
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from xml.etree import ElementTree as ET

from . import exactness

__all__ = [
    "ITEM",
    "EXPECTED_SNAPSHOT",
    "radix_cell",
    "folder_snapshot",
    "audit",
]

ITEM = (Path(__file__).resolve().parents[3] / "source_material" / "ToDo"
        / "exact_arithmetic_study" / "radix_grid_pure_int")

EXPECTED_SNAPSHOT: Dict[str, object] = {
    "files": 13,
    "bytes": 28227374,
    "python": 2,
    "text": 2,
    "png": 4,
    "html": 1,
    "json": 1,
    "csv": 1,
    "xlsx": 1,
    "other": 1,
    "sha256": "19454a1f02da307b57f26ecafa32bb39e55abc678b9ce3a0fd5428628d7fa634",
}

EXPECTED_DS_STORE_BYTES = 6148

EXPECTED_PNG: Dict[str, Tuple[int, int]] = {
    "Screenshot_radix_grid_pure_int.png": (1350, 967),
    "radix_coprimes_only.png": (2075, 2100),
    "radix_ecw_heatmap.png": (2212, 1967),
    "radix_exact_only.png": (2075, 2100),
}

EXPECTED_ECW: Dict[int, int] = {
    0: 8333, 1: 10962, 2: 15619, 3: 15365,
    4: 9574, 5: 4424, 6: 1134, 7: 125,
}

SMOOTH_DENOMINATORS = (
    1, 2, 4, 5, 8, 10, 16, 20, 25, 32, 40, 50, 64, 80, 100, 125, 128,
    160, 200, 250, 256)

XLSX_NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "dcterms": "http://purl.org/dc/terms/",
}


def radix_cell(n: int, d: int, precision_k: int = 12) -> Dict[str, object]:
    """One exact radix-grid cell, re-derived with integers only."""
    if n < 1 or d < 1:
        raise ValueError("n and d must be positive integers")
    if precision_k < 1:
        raise ValueError("precision_k must be a positive integer")
    g = gcd(n, d)
    n_prime = n // g
    d_prime = d // g
    temp = d_prime
    while temp % 2 == 0:
        temp //= 2
    while temp % 5 == 0:
        temp //= 5
    is_exact = temp == 1
    multiplier = 10 ** precision_k
    if is_exact:
        remainder = 0
        delta_string = "0." + "0" * precision_k
        intensity = 0
        hex_color = "#00FF00"
        ecw = 0
    else:
        remainder = (n_prime * multiplier) % d_prime
        delta_string = f"0.{remainder:0{precision_k}d}"
        intensity = (remainder * 255) // (d_prime - 1)
        green = 255 - intensity
        hex_color = f"#FF{green:02X}00"
        ecw = remainder.bit_count()
    return {
        "n": n,
        "d": d,
        "is_exact": is_exact,
        "remainder": remainder,
        "delta_numerator": remainder,
        "delta_denominator": multiplier,
        "delta_exact_string": delta_string,
        "intensity_0_to_255": intensity,
        "hex_color": hex_color,
        "hamming_weight_ecw": ecw,
    }


def _folder_pairs() -> List[Tuple[str, Path]]:
    pairs = []
    for path in ITEM.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ITEM)
        if "__pycache__" in relative.parts or path.suffix in {".pyc", ".pyo"}:
            continue
        pairs.append((relative.as_posix(), path))
    return sorted(pairs)


def _cache_files() -> List[str]:
    found = []
    for path in ITEM.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ITEM)
        if ("__pycache__" in relative.parts
                or path.suffix in {".pyc", ".pyo"}):
            found.append(relative.as_posix())
    return sorted(found)


def _png_header(data: bytes) -> Dict[str, object]:
    signature = data[:8] == b"\x89PNG\r\n\x1a\n"
    width = int.from_bytes(data[16:20], "big") if len(data) >= 24 else -1
    height = int.from_bytes(data[20:24], "big") if len(data) >= 24 else -1
    return {
        "signature": signature,
        "width": width,
        "height": height,
        "bit_depth": data[24] if len(data) >= 25 else -1,
        "color_type": data[25] if len(data) >= 26 else -1,
    }


def folder_snapshot() -> Dict[str, object]:
    """Count files, bytes, suffixes, PNG headers and the folder digest."""
    pairs = _folder_pairs()
    digest = integrity_stream.sha256()
    total = 0
    kinds = Counter()
    ds_store_bytes = 0
    png_headers: Dict[str, Dict[str, object]] = {}
    for relative, path in pairs:
        data = path.read_bytes()
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(integrity_stream.sha256(data).digest())
        total += len(data)
        suffix = path.suffix.lower()
        if suffix == ".py":
            kinds["python"] += 1
        elif suffix == ".txt":
            kinds["text"] += 1
        elif suffix == ".png":
            kinds["png"] += 1
        elif suffix == ".html":
            kinds["html"] += 1
        elif suffix == ".json":
            kinds["json"] += 1
        elif suffix == ".csv":
            kinds["csv"] += 1
        elif suffix == ".xlsx":
            kinds["xlsx"] += 1
        else:
            kinds["other"] += 1
        if path.name == ".DS_Store":
            ds_store_bytes += len(data)
        if suffix == ".png":
            header = _png_header(data)
            header["bytes"] = len(data)
            png_headers[relative] = header
    cache_files = _cache_files()
    png_ok = (
        set(png_headers) == set(EXPECTED_PNG)
        and all(
            bool(png_headers[name]["signature"])
            and png_headers[name]["width"] == size[0]
            and png_headers[name]["height"] == size[1]
            and png_headers[name]["bit_depth"] == 8
            and png_headers[name]["color_type"] == 6
            for name, size in EXPECTED_PNG.items())
    )
    result: Dict[str, object] = {
        "files": len(pairs),
        "bytes": total,
        "python": kinds["python"],
        "text": kinds["text"],
        "png": kinds["png"],
        "html": kinds["html"],
        "json": kinds["json"],
        "csv": kinds["csv"],
        "xlsx": kinds["xlsx"],
        "other": kinds["other"],
        "sha256": digest.hexdigest(),
        "ds_store_bytes": ds_store_bytes,
        "png_headers": png_headers,
        "png_ok": png_ok,
        "no_cache": len(cache_files) == 0,
        "cache_files": cache_files,
    }
    result["matches_recorded"] = (
        result["files"] == EXPECTED_SNAPSHOT["files"]
        and result["bytes"] == EXPECTED_SNAPSHOT["bytes"]
        and all(result[key] == EXPECTED_SNAPSHOT[key]
                for key in ("python", "text", "png", "html", "json", "csv",
                            "xlsx", "other", "sha256"))
        and ds_store_bytes == EXPECTED_DS_STORE_BYTES
    )
    return result


def _supplied_static() -> Dict[str, object]:
    """Static facts of the two supplied Python files, without running them."""
    result: Dict[str, object] = {
        "python_files": 0,
        "all_parse": True,
        "parse_errors": [],
        "files": {},
        "numpy_files": [],
        "matplotlib_files": [],
    }
    for name in ("pure_integer_radix_grid.py", "radix_pngs_1.py"):
        path = ITEM / name
        result["python_files"] += 1
        source = path.read_text(encoding="utf-8")
        lines = len(source.splitlines())
        try:
            tree = ast.parse(source)
        except SyntaxError as exc:
            result["all_parse"] = False
            result["parse_errors"].append(f"{name}: {exc}")
            continue
        imports = set()
        literals = 0
        calls = 0
        true_divisions = 0
        division_by_255_float = False
        grid_loaded = False
        grid_stored = False
        default_precision = None
        executed_precision = None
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
                imports.update(alias.name.split(".")[0]
                               for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.add(node.module.split(".")[0])
            if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
                true_divisions += 1
                if (isinstance(node.right, ast.Constant)
                        and isinstance(node.right.value, float)
                        and node.right.value == 255):
                    division_by_255_float = True
            if isinstance(node, ast.Name):
                if node.id == "grid" and isinstance(node.ctx, ast.Load):
                    grid_loaded = True
                if node.id == "grid" and isinstance(node.ctx, ast.Store):
                    grid_stored = True
            if isinstance(node, ast.FunctionDef) and node.name == (
                    "generate_pure_integer_radix_grid"):
                args = node.args
                if args.defaults:
                    value = args.defaults[-1]
                    if (isinstance(value, ast.Constant)
                            and isinstance(value.value, int)
                            and not isinstance(value.value, bool)):
                        default_precision = value.value
            if (isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name)
                    and node.func.id == "generate_pure_integer_radix_grid"):
                for keyword in node.keywords:
                    if keyword.arg == "precision_k":
                        if (isinstance(keyword.value, ast.Constant)
                                and isinstance(keyword.value.value, int)
                                and not isinstance(keyword.value.value, bool)):
                            executed_precision = keyword.value.value
        info: Dict[str, object] = {
            "lines": lines,
            "imports": sorted(imports),
            "float_literals": literals,
            "float_calls": calls,
            "true_divisions": true_divisions,
            "division_by_255_float": division_by_255_float,
            "grid_loaded": grid_loaded,
            "grid_stored": grid_stored,
            "grid_defined": grid_stored,
            "imports_supplied": sorted(
                imports & {"pure_integer_radix_grid", "radix_pngs_1"}),
        }
        if name == "pure_integer_radix_grid.py":
            info["default_precision_k"] = default_precision
            info["executed_precision_k"] = executed_precision
            result["generator_lines"] = lines
            result["generator_imports"] = sorted(imports)
            result["generator_float_literals"] = literals
            result["generator_float_calls"] = calls
            result["generator_true_divisions"] = true_divisions
            result["generator_default_precision_k"] = default_precision
            result["generator_executed_precision_k"] = executed_precision
            result["generator_no_floats"] = (
                literals == 0 and calls == 0 and true_divisions == 0)
        else:
            info["undefined_grid"] = grid_loaded and not grid_stored
            result["renderer_lines"] = lines
            result["renderer_imports"] = sorted(imports)
            result["renderer_float_literals"] = literals
            result["renderer_float_calls"] = calls
            result["renderer_true_divisions"] = true_divisions
            result["renderer_division_by_255_float"] = division_by_255_float
            result["renderer_imports_numpy"] = "numpy" in imports
            result["renderer_imports_matplotlib"] = "matplotlib" in imports
            result["renderer_grid_loaded"] = grid_loaded
            result["renderer_grid_defined"] = grid_stored
            result["renderer_undefined_grid"] = grid_loaded and not grid_stored
        result["files"][name] = info
        if "numpy" in imports:
            result["numpy_files"].append(name)
        if "matplotlib" in imports:
            result["matplotlib_files"].append(name)
    return result


def _expected_grid() -> List[List[Dict[str, object]]]:
    return [[radix_cell(n, d) for d in range(1, 257)]
            for n in range(1, 257)]


def _grid_report(stored: object,
                 expected: List[List[Dict[str, object]]]) -> Dict[str, object]:
    structural_ok = (
        isinstance(stored, list)
        and len(stored) == 256
        and all(isinstance(row, list) and len(row) == 256 for row in stored)
    )
    cells = 0
    failures = 0
    failure_examples: List[Dict[str, object]] = []
    for n in range(1, 257):
        for d in range(1, 257):
            cells += 1
            got = None
            if structural_ok:
                got = stored[n - 1][d - 1]
            wanted = expected[n - 1][d - 1]
            if got != wanted:
                failures += 1
                if len(failure_examples) < 20:
                    failure_examples.append(
                        {"n": n, "d": d, "got": got, "expected": wanted})
    exact = 0
    coprime = 0
    max_ecw = 0
    ecw_hist = Counter()
    hexes = Counter()
    intensities = Counter()
    noisy_intensities: List[int] = []
    noisy_gcd_gt_1 = 0
    zero_remainder_iff_exact = True
    noisy_remainder_nonzero = 0
    classes: Dict[Tuple[int, int], str] = {}
    reduced_color_failures = 0
    for n in range(1, 257):
        for d in range(1, 257):
            cell = expected[n - 1][d - 1]
            is_exact = bool(cell["is_exact"])
            remainder = int(cell["remainder"])
            ecw = int(cell["hamming_weight_ecw"])
            if is_exact:
                exact += 1
            else:
                max_ecw = max(max_ecw, ecw)
                noisy_intensities.append(int(cell["intensity_0_to_255"]))
                if remainder != 0:
                    noisy_remainder_nonzero += 1
                if gcd(n, d) > 1:
                    noisy_gcd_gt_1 += 1
            if (remainder == 0) != is_exact:
                zero_remainder_iff_exact = False
            g = gcd(n, d)
            if g == 1:
                coprime += 1
            ecw_hist[ecw] += 1
            hexes[str(cell["hex_color"])] += 1
            intensities[int(cell["intensity_0_to_255"])] += 1
            key = (n // g, d // g)
            color = str(cell["hex_color"])
            if key in classes:
                if classes[key] != color:
                    reduced_color_failures += 1
            else:
                classes[key] = color
    noisy = cells - exact
    exact_ok = (
        structural_ok and cells == 65536 and failures == 0
        and exact == 8333 and noisy == 57203 and coprime == 39895
        and max_ecw == 7 and dict(ecw_hist) == EXPECTED_ECW
        and len(hexes) == 255 and hexes.get("#00FF00", 0) == 8333
        and hexes.get("#FF0000", 0) == 1363
        and hexes.get("#FFFF00", 0) == 0
        and min(noisy_intensities) == 1
        and max(noisy_intensities) == 255
        and min(intensities) == 0 and max(intensities) == 255
        and reduced_color_failures == 0
        and zero_remainder_iff_exact
        and noisy_remainder_nonzero == noisy
    )
    return {
        "rows": len(stored) if isinstance(stored, list) else 0,
        "cols": (len(stored[0]) if isinstance(stored, list)
                 and stored and isinstance(stored[0], list) else 0),
        "structural_ok": structural_ok,
        "cells": cells,
        "cells_ok": cells - failures,
        "failures": failures,
        "failure_examples": failure_examples,
        "exact": exact,
        "noisy": noisy,
        "coprime": coprime,
        "max_ecw": max_ecw,
        "ecw_histogram": {key: ecw_hist[key] for key in sorted(ecw_hist)},
        "hex_colors_unique": len(hexes),
        "green": hexes.get("#00FF00", 0),
        "red": hexes.get("#FF0000", 0),
        "yellow": hexes.get("#FFFF00", 0),
        "noisy_intensity_min": min(noisy_intensities),
        "noisy_intensity_max": max(noisy_intensities),
        "noisy_cells_with_gcd_gt_1": noisy_gcd_gt_1,
        "zero_remainder_iff_exact": zero_remainder_iff_exact,
        "noisy_remainder_nonzero": noisy_remainder_nonzero,
        "reduced_color_classes": len(classes),
        "reduced_color_failures": reduced_color_failures,
        "all_ok": exact_ok,
    }


def _csv_report(expected: List[List[Dict[str, object]]]) -> Dict[str, object]:
    path = ITEM / "radix_grid_pure_int.csv"
    with path.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))
    failures = 0
    examples: List[str] = []
    header_ok = (
        len(rows) > 0 and len(rows[0]) == 257
        and rows[0][0] == "n\\d"
        and rows[0][1:] == [str(d) for d in range(1, 257)])
    if not header_ok:
        failures += 1
        examples.append("header")
    color_cells = 0
    colors_ok = 0
    for n in range(1, 257):
        row = rows[n] if n < len(rows) else []
        if len(row) != 257:
            failures += 1
            if len(examples) < 20:
                examples.append(f"row {n} length {len(row)}")
            continue
        if row[0] != str(n):
            failures += 1
            if len(examples) < 20:
                examples.append(f"row {n} label {row[0]!r}")
        for d in range(1, 257):
            color_cells += 1
            wanted = str(expected[n - 1][d - 1]["hex_color"])
            if row[d] == wanted:
                colors_ok += 1
            else:
                failures += 1
                if len(examples) < 20:
                    examples.append(f"cell {n},{d}")
    return {
        "rows": len(rows),
        "cols": len(rows[0]) if rows else 0,
        "header0": rows[0][0] if rows and rows[0] else "",
        "header_ok": header_ok,
        "color_cells": color_cells,
        "colors_ok": colors_ok,
        "failures": failures,
        "failure_examples": examples,
        "ok": (
            len(rows) == 257 and header_ok and color_cells == 65536
            and colors_ok == 65536 and failures == 0),
    }


def _html_report(expected: List[List[Dict[str, object]]]) -> Dict[str, object]:
    path = ITEM / "radix_grid_pure_int.html"
    html = path.read_text(encoding="utf-8")
    pattern = re.compile(
        r'<td style="background-color: (#[0-9A-F]{6});" '
        r'title="n=(\d+), d=(\d+)\nIs Exact: (True|False)\n'
        r'Delta: ([^"]+)"></td>')
    matches = pattern.findall(html)
    tr_count = html.count("<tr>")
    td_count = html.count("<td")
    th_count = html.count("<th")
    table_count = html.count("<table")
    failures = 0
    examples: List[str] = []
    if tr_count != 257:
        failures += 1
        examples.append(f"tr count {tr_count}")
    if td_count != 65536:
        failures += 1
        examples.append(f"td count {td_count}")
    if th_count != 513:
        failures += 1
        examples.append(f"th count {th_count}")
    if table_count != 1:
        failures += 1
        examples.append(f"table count {table_count}")
    if len(matches) != 65536:
        failures += 1
        examples.append(f"matched cells {len(matches)}")
    cells_ok = 0
    for index in range(65536):
        n = index // 256 + 1
        d = index % 256 + 1
        cell = expected[n - 1][d - 1]
        wanted = (
            str(cell["hex_color"]),
            str(n),
            str(d),
            "True" if cell["is_exact"] else "False",
            str(cell["delta_exact_string"]),
        )
        if index < len(matches) and matches[index] == wanted:
            cells_ok += 1
        else:
            failures += 1
            if len(examples) < 20:
                examples.append(f"cell {n},{d}")
    return {
        "tables": table_count,
        "tr": tr_count,
        "td": td_count,
        "th": th_count,
        "matched": len(matches),
        "cells_ok": cells_ok,
        "failures": failures,
        "failure_examples": examples,
        "ok": (
            table_count == 1 and tr_count == 257 and td_count == 65536
            and th_count == 513 and len(matches) == 65536
            and cells_ok == 65536 and failures == 0),
    }


def _col_letter(index: int) -> str:
    letters = ""
    value = index
    while value > 0:
        value, remainder = divmod(value - 1, 26)
        letters = chr(65 + remainder) + letters
    return letters


def _cell_text(cell: ET.Element) -> Optional[str]:
    inline = cell.find("m:is/m:t", XLSX_NS)
    if inline is not None:
        return inline.text or ""
    value = cell.find("m:v", XLSX_NS)
    if value is not None:
        return value.text or ""
    return None


def _xlsx_report(expected: List[List[Dict[str, object]]]) -> Dict[str, object]:
    path = ITEM / "radix_grid_pure_int.xlsx"
    with zipfile.ZipFile(path, "r") as archive:
        cec_ok = archive.testzip() is None
        members = len(archive.namelist())
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        sheet_elements = workbook.findall("m:sheets/m:sheet", XLSX_NS)
        sheet_names = [item.attrib.get("name", "") for item in sheet_elements]
        sheet_name = sheet_names[0] if len(sheet_names) == 1 else ""
        styles = ET.fromstring(archive.read("xl/styles.xml"))
        fills: List[Tuple[Optional[str], Optional[str]]] = []
        for fill in styles.findall("m:fills/m:fill", XLSX_NS):
            pattern_fill = fill.find("m:patternFill", XLSX_NS)
            pattern_type = (pattern_fill.attrib.get("patternType")
                            if pattern_fill is not None else None)
            foreground = (pattern_fill.find("m:fgColor", XLSX_NS)
                          if pattern_fill is not None else None)
            rgb = foreground.attrib.get("rgb") if foreground is not None else None
            fills.append((pattern_type, rgb))
        solid_rgbs = [
            rgb for pattern_type, rgb in fills
            if pattern_type == "solid" and rgb is not None]
        style_rgbs: List[Optional[str]] = []
        for xf in styles.findall("m:cellXfs/m:xf", XLSX_NS):
            fill_id = int(xf.attrib.get("fillId", "0"))
            if 0 <= fill_id < len(fills):
                _, rgb = fills[fill_id]
                if (rgb is not None and len(rgb) == 8
                        and rgb.startswith("00")):
                    style_rgbs.append(rgb[2:])
                else:
                    style_rgbs.append(None)
            else:
                style_rgbs.append(None)
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
        dimension_element = sheet.find("m:dimension", XLSX_NS)
        dimension = (dimension_element.attrib.get("ref", "")
                     if dimension_element is not None else "")
        rows = sheet.findall(".//m:sheetData/m:row", XLSX_NS)
        app = ET.fromstring(archive.read("docProps/app.xml"))
        app_text = "".join(app.itertext())
        core = ET.fromstring(archive.read("docProps/core.xml"))
        created = core.findtext("dcterms:created", default="",
                                namespaces=XLSX_NS)
        modified = core.findtext("dcterms:modified", default="",
                                 namespaces=XLSX_NS)
    failures = 0
    examples: List[str] = []
    all_rows_257 = True
    color_cells = 0
    colors_ok = 0
    for row_index in range(1, 258):
        if row_index > len(rows):
            failures += 1
            if len(examples) < 20:
                examples.append(f"missing row {row_index}")
            all_rows_257 = False
            continue
        row = rows[row_index - 1]
        if row.attrib.get("r") != str(row_index):
            failures += 1
            if len(examples) < 20:
                examples.append(f"row attr {row.attrib.get('r')}")
        cells = row.findall("m:c", XLSX_NS)
        if len(cells) != 257:
            all_rows_257 = False
            failures += 1
            if len(examples) < 20:
                examples.append(f"row {row_index} cells {len(cells)}")
        if row_index == 1:
            if not cells:
                failures += 1
                continue
            first = cells[0]
            if (first.attrib.get("r") != "A1"
                    or first.attrib.get("t") != "inlineStr"
                    or _cell_text(first) != "n\\d"):
                failures += 1
                if len(examples) < 20:
                    examples.append("A1 header")
            for d in range(1, 257):
                column = d + 1
                index = column - 1
                if index >= len(cells):
                    failures += 1
                    if len(examples) < 20:
                        examples.append(f"header {d}")
                    continue
                cell = cells[index]
                coordinate = f"{_col_letter(column)}1"
                if (cell.attrib.get("r") != coordinate
                        or cell.attrib.get("t") != "n"
                        or _cell_text(cell) != str(d)):
                    failures += 1
                    if len(examples) < 20:
                        examples.append(f"header cell {coordinate}")
        else:
            n = row_index - 1
            if not cells:
                failures += 1
                continue
            first = cells[0]
            if (first.attrib.get("r") != f"A{row_index}"
                    or _cell_text(first) != str(n)):
                failures += 1
                if len(examples) < 20:
                    examples.append(f"A{row_index} label")
            for d in range(1, 257):
                column = d + 1
                index = column - 1
                color_cells += 1
                if index >= len(cells):
                    failures += 1
                    if len(examples) < 20:
                        examples.append(f"cell {n},{d} missing")
                    continue
                cell = cells[index]
                coordinate = f"{_col_letter(column)}{row_index}"
                style_text = cell.attrib.get("s")
                style_ok = style_text is not None and style_text.isdigit()
                style_index = int(style_text) if style_ok else -1
                style_rgb = (
                    style_rgbs[style_index]
                    if 0 <= style_index < len(style_rgbs) else None)
                wanted = str(expected[n - 1][d - 1]["hex_color"])[1:]
                if (cell.attrib.get("r") == coordinate
                        and style_ok and style_rgb == wanted):
                    colors_ok += 1
                else:
                    failures += 1
                    if len(examples) < 20:
                        examples.append(f"cell {n},{d} style {style_text}")
    solid_ok = (
        len(fills) == 257 and len(solid_rgbs) == 255
        and len(set(solid_rgbs)) == 255 and len(style_rgbs) == 256)
    if len(rows) != 257:
        failures += 1
        if len(examples) < 20:
            examples.append(f"rows {len(rows)}")
    if not solid_ok:
        failures += 1
        examples.append("style fill table")
    return {
        "crc_ok": cec_ok,
        "members": members,
        "sheet": sheet_name,
        "sheet_names": sheet_names,
        "dimension": dimension,
        "rows": len(rows),
        "all_rows_257_cells": all_rows_257,
        "fills": len(fills),
        "solid_fills": len(solid_rgbs),
        "unique_solid_rgb": len(set(solid_rgbs)),
        "cell_styles": len(style_rgbs),
        "color_cells": color_cells,
        "colors_ok": colors_ok,
        "failures": failures,
        "failure_examples": examples,
        "app": app_text,
        "created_stored": created,
        "modified_stored": modified,
        "metadata_stored_only": True,
        "ok": (
            cec_ok and members == 9 and sheet_name == "Radix Grid"
            and dimension == "A1:IW257" and len(rows) == 257
            and all_rows_257 and len(fills) == 257 and len(solid_rgbs) == 255
            and len(set(solid_rgbs)) == 255 and len(style_rgbs) == 256
            and color_cells == 65536 and colors_ok == 65536
            and failures == 0),
    }


def _documents(expected: List[List[Dict[str, object]]],
               grid_report: Dict[str, object]) -> Dict[str, object]:
    pure_note = (ITEM / "Pure Integer Radix Grid.txt").read_text(
        encoding="utf-8")
    application_note = (ITEM / "Mathematical Application.txt").read_text(
        encoding="utf-8")
    smooth_failures = 0
    for d in SMOOTH_DENOMINATORS:
        for n in range(1, 257):
            if not expected[n - 1][d - 1]["is_exact"]:
                smooth_failures += 1
    diagonal_exact = all(
        bool(expected[n - 1][n - 1]["is_exact"]) for n in range(1, 257))
    diagonal_coprime_count = sum(
        1 for n in range(1, 257) if gcd(n, n) == 1)
    diagonal_only_1_1 = (
        diagonal_coprime_count == 1
        and all(gcd(n, n) != 1 for n in range(2, 257)))
    half_cells = 0
    half_failures = 0
    double_cells = 0
    double_failures = 0
    for n in range(1, 257):
        for d in range(1, 257):
            if 2 * n == d:
                half_cells += 1
                if not expected[n - 1][d - 1]["is_exact"]:
                    half_failures += 1
            if n == 2 * d:
                double_cells += 1
                if not expected[n - 1][d - 1]["is_exact"]:
                    double_failures += 1
    yellow_endpoint_absent = int(grid_report["yellow"]) == 0
    exact_count_matches = (
        "8,333" in pure_note and int(grid_report["exact"]) == 8333)
    nonzero_all_noisy = (
        int(grid_report["noisy_remainder_nonzero"])
        == int(grid_report["noisy"]))
    finite_ok = (
        len(pure_note.splitlines()) == 91
        and len(application_note.splitlines()) == 18
        and exact_count_matches
        and len(SMOOTH_DENOMINATORS) == 21
        and smooth_failures == 0
        and diagonal_exact
        and diagonal_coprime_count == 1
        and diagonal_only_1_1
        and half_cells == 128 and half_failures == 0
        and double_cells == 128 and double_failures == 0
        and bool(grid_report["zero_remainder_iff_exact"])
        and nonzero_all_noisy
        and int(grid_report["reduced_color_failures"]) == 0
        and yellow_endpoint_absent
    )
    return {
        "text_files": 2,
        "pure_note_lines": len(pure_note.splitlines()),
        "application_note_lines": len(application_note.splitlines()),
        "exact_count_matches": exact_count_matches,
        "yellow_claim_in_note": "#FFFF00" in pure_note,
        "yellow_endpoint_absent": yellow_endpoint_absent,
        "smooth_denominators": list(SMOOTH_DENOMINATORS),
        "smooth_denominator_count": len(SMOOTH_DENOMINATORS),
        "smooth_columns_all_exact": smooth_failures == 0,
        "smooth_column_failures": smooth_failures,
        "diagonal_all_exact": diagonal_exact,
        "diagonal_coprime_count": diagonal_coprime_count,
        "diagonal_only_1_1": diagonal_only_1_1,
        "ratio_half_cells": half_cells,
        "ratio_half_all_exact": half_failures == 0,
        "ratio_double_cells": double_cells,
        "ratio_double_all_exact": double_failures == 0,
        "zero_remainder_iff_exact": grid_report["zero_remainder_iff_exact"],
        "nonzero_remainder_all_noisy": nonzero_all_noisy,
        "entropy_wording_present": "entropy" in pure_note.lower(),
        "application_claim_present": "Squares in a Square" in application_note,
        "qualitative_entropy_refused": True,
        "application_refused": True,
        "all_finite_ok": finite_ok,
    }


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
    return {
        "float_literals": literals,
        "float_calls": calls,
        "float_sites": literals + calls,
        "float_site_scan": scan,
        "certain_float_divisions": len(divisions),
        "inexact_imports": sorted(
            name for name in imports
            if name in {"numpy", "scipy", "statistics", "decimal", "random"}),
        "imports_supplied": any(
            name in imports
            for name in {"pure_integer_radix_grid", "radix_pngs_1",
                         "exact_arithmetic_study"}),
    }


def _refusals() -> Dict[str, object]:
    return {
        "png_pixels_refused": True,
        "ds_store_refused": True,
        "xlsx_visual_formatting_refused": True,
        "xlsx_timestamps_stored_only": True,
        "yellow_endpoint_absent_recorded": True,
        "qualitative_entropy_refused": True,
        "squares_packing_application_refused": True,
        "supplied_scripts_not_run": True,
        "held_checks_run": False,
        "lean_verified": False,
    }


@lru_cache(maxsize=1)
def audit() -> Dict[str, object]:
    """The read-only exact audit of folder radix_grid_pure_int; marks first."""
    folder = folder_snapshot()
    static = _supplied_static()
    expected = _expected_grid()
    stored = json.loads((ITEM / "radix_grid_pure_int.json").read_text(
        encoding="utf-8"))
    grid = _grid_report(stored, expected)
    csv_report = _csv_report(expected)
    html_report = _html_report(expected)
    xlsx_report = _xlsx_report(expected)
    documents = _documents(expected, grid)
    self_static = _self_static()
    refusals = _refusals()
    folder_after = folder_snapshot()
    folder["unchanged_after"] = (
        folder_after["sha256"] == folder["sha256"]
        and folder_after["files"] == folder["files"]
        and folder_after["bytes"] == folder["bytes"]
        and bool(folder_after["no_cache"]))
    cross_ok = (
        bool(csv_report["ok"]) and bool(html_report["ok"])
        and bool(xlsx_report["ok"]))
    met = {
        "F1": (
            bool(folder["matches_recorded"])
            and bool(folder["no_cache"])
            and len(folder["cache_files"]) == 0
            and folder["ds_store_bytes"] == EXPECTED_DS_STORE_BYTES
            and bool(folder["png_ok"])
            and bool(folder["unchanged_after"])),
        "F2": (
            bool(static["all_parse"])
            and static["python_files"] == 2
            and static["generator_lines"] == 89
            and static["generator_imports"] == ["csv", "json", "math"]
            and static["generator_float_literals"] == 0
            and static["generator_float_calls"] == 0
            and static["generator_true_divisions"] == 0
            and static["generator_no_floats"] is True
            and static["generator_default_precision_k"] == 6
            and static["generator_executed_precision_k"] == 12
            and static["renderer_lines"] == 67
            and static["renderer_imports"] == ["math", "matplotlib", "numpy"]
            and static["renderer_float_literals"] == 5
            and static["renderer_imports_numpy"] is True
            and static["renderer_imports_matplotlib"] is True
            and static["renderer_division_by_255_float"] is True
            and static["renderer_undefined_grid"] is True
            and self_static["float_sites"] == 0
            and self_static["float_site_scan"] == {}
            and self_static["certain_float_divisions"] == 0
            and self_static["inexact_imports"] == []
            and not self_static["imports_supplied"]),
        "F3": (
            bool(grid["all_ok"])
            and grid["rows"] == 256 and grid["cols"] == 256
            and grid["cells"] == 65536 and grid["cells_ok"] == 65536
            and grid["failures"] == 0
            and grid["exact"] == 8333 and grid["noisy"] == 57203
            and grid["coprime"] == 39895 and grid["max_ecw"] == 7
            and grid["ecw_histogram"] == EXPECTED_ECW
            and grid["hex_colors_unique"] == 255
            and grid["green"] == 8333 and grid["red"] == 1363
            and grid["yellow"] == 0
            and grid["noisy_intensity_min"] == 1
            and grid["noisy_intensity_max"] == 255),
        "F4": (
            bool(csv_report["ok"]) and csv_report["rows"] == 257
            and csv_report["cols"] == 257
            and csv_report["header0"] == "n\\d"
            and csv_report["color_cells"] == 65536
            and csv_report["colors_ok"] == 65536
            and bool(html_report["ok"]) and html_report["tables"] == 1
            and html_report["tr"] == 257 and html_report["td"] == 65536
            and html_report["th"] == 513 and html_report["matched"] == 65536
            and html_report["cells_ok"] == 65536
            and bool(xlsx_report["ok"])
            and bool(xlsx_report["crc_ok"])
            and xlsx_report["members"] == 9
            and xlsx_report["sheet"] == "Radix Grid"
            and xlsx_report["dimension"] == "A1:IW257"
            and xlsx_report["rows"] == 257
            and xlsx_report["fills"] == 257
            and xlsx_report["solid_fills"] == 255
            and xlsx_report["unique_solid_rgb"] == 255
            and xlsx_report["cell_styles"] == 256
            and xlsx_report["color_cells"] == 65536
            and xlsx_report["colors_ok"] == 65536),
        "F5": (
            bool(documents["all_finite_ok"])
            and documents["pure_note_lines"] == 91
            and documents["application_note_lines"] == 18
            and documents["exact_count_matches"] is True
            and documents["smooth_denominator_count"] == 21
            and documents["smooth_columns_all_exact"] is True
            and documents["diagonal_all_exact"] is True
            and documents["diagonal_coprime_count"] == 1
            and documents["diagonal_only_1_1"] is True
            and documents["ratio_half_cells"] == 128
            and documents["ratio_half_all_exact"] is True
            and documents["ratio_double_cells"] == 128
            and documents["ratio_double_all_exact"] is True
            and documents["zero_remainder_iff_exact"] is True
            and documents["nonzero_remainder_all_noisy"] is True
            and documents["yellow_endpoint_absent"] is True
            and documents["qualitative_entropy_refused"] is True
            and documents["application_refused"] is True),
        "F6": (
            all(value is True for key, value in refusals.items()
                if key not in ("held_checks_run", "lean_verified"))
            and refusals["held_checks_run"] is False
            and refusals["lean_verified"] is False
            and documents["qualitative_entropy_refused"] is True
            and documents["application_refused"] is True
            and xlsx_report["metadata_stored_only"] is True),
        "F7": (
            self_static["float_sites"] == 0
            and self_static["float_site_scan"] == {}
            and self_static["certain_float_divisions"] == 0
            and self_static["inexact_imports"] == []
            and not self_static["imports_supplied"]
            and bool(folder["unchanged_after"])
            and cross_ok),
        "F8": (
            bool(folder["matches_recorded"])
            and bool(folder["no_cache"])
            and len(folder["cache_files"]) == 0
            and bool(folder["unchanged_after"])),
    }
    missed = [name for name, held in met.items() if not held]
    return {
        "folder": folder,
        "static": static,
        "grid": grid,
        "cross_format": {
            "csv": csv_report,
            "html": html_report,
            "xlsx": xlsx_report,
        },
        "documents": documents,
        "self_static": self_static,
        "refusals": refusals,
        "marks": {
            "declared": list(met),
            "met": [name for name, held in met.items() if held],
            "missed": missed,
            "met_count": len(met) - len(missed),
            "count": len(met),
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=1, sort_keys=True, default=str))
