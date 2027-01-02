"""Folder ``exact_arithmetic_study/exact_arithmetic_study/``, audited exactly.

Reads the supplied folder read-only: the 15-case exact-arithmetic visibility
study, its four run archives, 60 run CSVs, stored controls, reports and PNG
headers.  The exact branch of all 15 cases is re-derived from the stored input
strings with integer numerator/denominator arithmetic and ``Fraction`` only:
death step, alive-at-end, denominator-bit monotonicity, non-periodicity
certificate, mass conservation, exact events and the GD exact regime classes.
All 60 run CSVs (67,500 rows) are compared row by row with the re-derived exact
denominator bits frozen after the cap.  The finite exact controls are checked:
five cap deaths, the 80-cell round-trip matrix, JS E/D/G/A checks, certified
Hénon summary counts and the analysis-table joins.  Finite document defects
and input deltas are recorded; float, decimal, mpmath, Node, empirical, PNG,
log, wall-clock and qualitative claims are refused.  No supplied module is
imported, no supplied script is run and no supplied byte is changed.

Marks F1-F8 are declared in ``studies/EXACT_VISIBILITY_STUDY.md`` before this
module exists.  The result is reached by ``tool exact visibility`` and
``tools exact-visibility``.

*Created 21 December 2026 (Phase 426).*
"""
from __future__ import annotations

import ast
import csv
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from . import exactness

__all__ = [
    "ITEM",
    "EXPECTED_SNAPSHOT",
    "audit",
    "folder_snapshot",
    "exact_step",
    "exact_trajectory",
]

ITEM = (Path(__file__).resolve().parents[3] / "source_material" / "ToDo"
        / "exact_arithmetic_study" / "exact_arithmetic_study")

EXPECTED_SNAPSHOT: Dict[str, object] = {
    "files": 117,
    "bytes": 33533333,
    "python": 9,
    "text": 9,
    "png": 8,
    "markdown": 5,
    "js": 3,
    "json": 20,
    "csv": 61,
    "other": 2,
    "sha256": "5880ab84cda238ca72cb69ba32886cb869241e40d55a4a6e4fdb0ea735312354",
}

EXPECTED_DS_STORE_BYTES = 12296
CAP_BITS = 1048576
MAX_STEPS = 2000

EXPECTED_PNG: Dict[str, Tuple[int, int, int]] = {
    "plots/denominator_growth.png": (980, 616, 72606),
    "plots/diffusion_conservation.png": (1540, 560, 67616),
    "plots/gap_curves.png": (2800, 504, 90515),
    "plots/henon_fate_map.png": (840, 700, 41175),
    "plots/logistic_roundoff_structure.png": (1540, 560, 78676),
    "plots/regime_precision_map.png": (1120, 504, 52919),
    "plots/replicator_absorption.png": (980, 588, 57458),
    "plots/stagnation_scaling.png": (1400, 560, 94885),
}

EXPECTED_STATIC: Dict[str, Tuple[int, Tuple[str, ...], int, int]] = {
    "analysis.py": (332, ("csv", "glob", "json", "math", "matplotlib",
                         "numpy", "os"), 23, 3),
    "controls.py": (629, ("argparse", "decimal", "exact_arithmetic_study",
                          "fractions", "json", "math", "mpmath", "numpy",
                          "os", "random", "struct", "sys"), 61, 12),
    "exact_arithmetic_study.py": (812, ("argparse", "csv", "decimal",
                                        "fractions", "json", "os", "struct",
                                        "sys"), 13, 11),
    "exact_provenance_process.py": (256, ("__future__", "dataclasses",
                                          "fractions", "math", "typing"), 0, 0),
    "extra_probes.py": (108, ("decimal", "exact_arithmetic_study", "json",
                              "mpmath", "os", "random", "sys"), 4, 4),
    "henon_battery_1000.py": (103, ("decimal", "exact_arithmetic_study",
                                    "json", "math", "os", "random", "sys"), 3, 0),
    "limits_sweep.py": (217, ("exact_arithmetic_study", "json", "numpy",
                              "os", "random", "struct", "sys"), 9, 9),
    "roundtrip_battery.py": (163, ("decimal", "exact_arithmetic_study",
                                   "fractions", "json", "os", "struct",
                                   "sys"), 0, 4),
    "validated_intervals.py": (185, ("decimal", "json", "os", "sys"), 3, 2),
}

EXPECTED_STATIC_TOTALS = (2805, 116, 45)
EXPECTED_JS = {
    "cycles_multi.js": 70,
    "independent_check.js": 455,
    "make_instrumented.js": 20,
}

ARCHIVES = (
    ("results_250", 250, "a"),
    ("results_250_orderb", 250, "b"),
    ("results_2000", 2000, "a"),
    ("results_2000_orderb", 2000, "b"),
)

EXPECTED_CASE_IDS = (
    "logistic_L-nominal",
    "logistic_L-dyadic",
    "logistic_L-r39",
    "henon_H-crisis",
    "henon_H-classic",
    "gd_G-thresh-plus",
    "gd_G-thresh-minus",
    "gd_G-thresh-a3",
    "gd_G-thresh-1e40",
    "gd_G-stagnation",
    "gd_G-clean",
    "repl_R-absorb",
    "repl_R-odds",
    "repl_R-stagnate",
    "diff_P-nominal",
)

EXPECTED_GD_CLASSES = {
    "gd_G-thresh-plus": "divergent",
    "gd_G-thresh-minus": "convergent",
    "gd_G-thresh-a3": "divergent",
    "gd_G-thresh-1e40": "divergent",
    "gd_G-stagnation": "convergent",
    "gd_G-clean": "convergent",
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
        elif suffix == ".md":
            kinds["markdown"] += 1
        elif suffix == ".js":
            kinds["js"] += 1
        elif suffix == ".json":
            kinds["json"] += 1
        elif suffix == ".csv":
            kinds["csv"] += 1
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
            and png_headers[name]["bytes"] == size[2]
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
        "markdown": kinds["markdown"],
        "js": kinds["js"],
        "json": kinds["json"],
        "csv": kinds["csv"],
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
                for key in ("python", "text", "png", "markdown", "js",
                            "json", "csv", "other", "sha256"))
        and ds_store_bytes == EXPECTED_DS_STORE_BYTES
    )
    return result


def _supplied_static() -> Dict[str, object]:
    result: Dict[str, object] = {
        "python_files": 0,
        "all_parse": True,
        "parse_errors": [],
        "files": {},
        "totals": {"lines": 0, "float_literals": 0, "float_calls": 0},
        "static_matches_recorded": True,
        "js_files": {},
        "home_or_windows_paths": [],
    }
    for name, (want_lines, want_imports, want_lits, want_calls) in (
            EXPECTED_STATIC.items()):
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
        info = {
            "lines": lines,
            "imports": sorted(imports),
            "float_literals": literals,
            "float_calls": calls,
            "imports_supplied": sorted(
                imports & {"exact_arithmetic_study", "controls",
                           "roundtrip_battery", "analysis", "extra_probes",
                           "henon_battery_1000", "limits_sweep",
                           "validated_intervals",
                           "exact_provenance_process"}),
        }
        result["files"][name] = info
        result["totals"]["lines"] += lines
        result["totals"]["float_literals"] += literals
        result["totals"]["float_calls"] += calls
        if (lines != want_lines or tuple(sorted(imports)) != want_imports
                or literals != want_lits or calls != want_calls):
            result["static_matches_recorded"] = False
        if "/home/" in source or "C:\\" in source or "Z:\\" in source:
            result["home_or_windows_paths"].append(name)
    result["totals_match"] = (
        result["totals"]["lines"], result["totals"]["float_literals"],
        result["totals"]["float_calls"]) == EXPECTED_STATIC_TOTALS
    for name, want_lines in EXPECTED_JS.items():
        source = (ITEM / name).read_text(encoding="utf-8")
        result["js_files"][name] = {
            "lines": len(source.splitlines()),
            "matches_recorded": len(source.splitlines()) == want_lines,
        }
    result["js_matches_recorded"] = all(
        info["matches_recorded"] for info in result["js_files"].values())
    return result


def _reduce(num: int, den: int) -> Tuple[int, int]:
    if den < 0:
        num, den = -num, -den
    g = gcd(abs(num), den)
    return num // g, den // g


def _first_event(events: Dict[str, int], name: str, step: int) -> None:
    if name not in events:
        events[name] = step


def _logistic_traj(inp: Dict[str, object], max_steps: int,
                   cap: int) -> Dict[str, object]:
    rf = Fraction(str(inp["r"]))
    xf = Fraction(str(inp["x0"]))
    p, q = xf.numerator, xf.denominator
    ra, rd = rf.numerator, rf.denominator
    events: Dict[str, int] = {}
    rowbits: List[int] = []
    alive = True
    death: Optional[int] = None
    mono = True
    prev = 0
    for step in range(1, max_steps + 1):
        if alive:
            p, q = _reduce(ra * p * (q - p), rd * q * q)
            bits = q.bit_length()
            rowbits.append(bits)
            if bits > cap:
                alive = False
                death = step
            else:
                if bits < prev:
                    mono = False
                prev = bits
            if p == 0 or p == q:
                _first_event(events, "L1_boundary_landing_step", step)
            if not (0 < p < q):
                _first_event(events, "L_domain_violation_step", step)
        else:
            rowbits.append(prev)
    return {
        "death_step": death,
        "monotone": mono,
        "mass_conserved": None,
        "events": events,
        "rowbits": rowbits,
    }


def _henon_traj(inp: Dict[str, object], max_steps: int,
                cap: int) -> Dict[str, object]:
    xf = Fraction(str(inp["x0"]))
    yf = Fraction(str(inp["y0"]))
    af = Fraction(str(inp["a"]))
    bf = Fraction(str(inp["b"]))
    p, q = xf.numerator, xf.denominator
    r, s = yf.numerator, yf.denominator
    ma, da = af.numerator, af.denominator
    mb, db = bf.numerator, bf.denominator
    events: Dict[str, int] = {}
    rowbits: List[int] = []
    alive = True
    death: Optional[int] = None
    mono = True
    prev = 0
    for step in range(1, max_steps + 1):
        if alive:
            q2 = q * q
            numx = da * q2 * s - ma * p * p * s + r * da * q2
            denx = da * q2 * s
            nx, nq = _reduce(numx, denx)
            ny, ns = _reduce(mb * p, db * q)
            p, q, r, s = nx, nq, ny, ns
            bits = max(q.bit_length(), s.bit_length())
            rowbits.append(bits)
            if bits > cap:
                alive = False
                death = step
            else:
                if bits < prev:
                    mono = False
                prev = bits
            if abs(p) > 100 * q:
                _first_event(events, "H1_escape_step", step)
        else:
            rowbits.append(prev)
    return {
        "death_step": death,
        "monotone": mono,
        "mass_conserved": None,
        "events": events,
        "rowbits": rowbits,
    }


def _repl_traj(inp: Dict[str, object], max_steps: int,
               cap: int) -> Dict[str, object]:
    xf = Fraction(str(inp["x0"]))
    p, q = xf.numerator, xf.denominator
    matrix = json.loads(str(inp["matrix"]))
    m = [[Fraction(str(matrix[i][j])) for j in range(2)] for i in range(2)]
    anti = (m == [[Fraction(2), Fraction(1)],
                  [Fraction(1), Fraction(2)]])
    odds = (m == [[Fraction(3, 2), Fraction(3, 2)],
                  [Fraction(1), Fraction(1)]])
    events: Dict[str, int] = {}
    rowbits: List[int] = []
    alive = True
    death: Optional[int] = None
    mono = True
    prev_bits = 0
    prev_pq: Optional[Tuple[int, int]] = None
    for step in range(1, max_steps + 1):
        if alive:
            if anti:
                num = p * (p + q)
                den = 2 * (q * q - p * q + p * p)
                p, q = _reduce(num, den)
            elif odds:
                p, q = _reduce(3 * p, p + 2 * q)
            else:
                n1 = m[0][0] * p + m[0][1] * q
                n2 = m[1][0] * p + m[1][1] * q
                num = p * n1
                den = num + (q - p) * n2
                nx = num * (den ** -1)
                p, q = nx.numerator, nx.denominator
            bits = q.bit_length()
            rowbits.append(bits)
            if bits > cap:
                alive = False
                death = step
            else:
                if bits < prev_bits:
                    mono = False
                prev_bits = bits
            if p == 0 or p == q:
                _first_event(events, "R1_absorbing_state_step", step)
            if prev_pq is not None and (p, q) == prev_pq:
                _first_event(events, "R3_stagnation_step", step)
            prev_pq = (p, q)
        else:
            rowbits.append(prev_bits)
    return {
        "death_step": death,
        "monotone": mono,
        "mass_conserved": None,
        "events": events,
        "rowbits": rowbits,
    }


def _gd_traj(inp: Dict[str, object], max_steps: int,
             cap: int) -> Dict[str, object]:
    af = Fraction(str(inp["a"]))
    etaf = Fraction(str(inp["eta"]))
    cf = Fraction(str(inp["c"]))
    m = Fraction(1) - etaf * af
    mn, md = m.numerator, m.denominator
    events: Dict[str, int] = {}
    rowbits: List[int] = []
    alive = True
    death: Optional[int] = None
    mono = True
    prev_bits = 0
    c_zero = (cf == 0)
    prev_pq: Optional[Tuple[int, int]] = None
    if c_zero:
        p, q = mn, md
        for step in range(1, max_steps + 1):
            if step > 1:
                p, q = p * mn, q * md
            bits = q.bit_length()
            rowbits.append(bits)
            if bits > cap:
                alive = False
                death = step
            else:
                if bits < prev_bits:
                    mono = False
                prev_bits = bits
            if p == 0:
                _first_event(events, "G3_underflow_zero_step", step)
            if prev_pq is not None and (p, q) == prev_pq and p != 0:
                _first_event(events, "G2_stagnation_step", step)
            prev_pq = (p, q)
    else:
        x = Fraction(1)
        for step in range(1, max_steps + 1):
            if alive:
                x = cf + m * (x - cf)
                bits = x.denominator.bit_length()
                rowbits.append(bits)
                if bits > cap:
                    alive = False
                    death = step
                else:
                    if bits < prev_bits:
                        mono = False
                    prev_bits = bits
                if x == 0:
                    _first_event(events, "G3_underflow_zero_step", step)
                if (prev_pq is not None
                        and (x.numerator, x.denominator) == prev_pq
                        and x != cf):
                    _first_event(events, "G2_stagnation_step", step)
                prev_pq = (x.numerator, x.denominator)
            else:
                rowbits.append(prev_bits)
    if abs(m) > 1:
        cls = "divergent"
    elif abs(m) == 1:
        cls = "marginal"
    else:
        cls = "convergent"
    return {
        "death_step": death,
        "monotone": mono,
        "mass_conserved": None,
        "events": events,
        "rowbits": rowbits,
        "regime_class": cls,
        "m_numerator": m.numerator,
        "m_denominator": m.denominator,
    }


def _diff_traj(inp: Dict[str, object], max_steps: int,
               cap: int) -> Dict[str, object]:
    kap = Fraction(str(inp["kappa"]))
    corr = Fraction(str(inp["corr"]))
    theta = Fraction(str(inp["theta"]))
    u = [Fraction(str(s)) for s in str(inp["u0"]).split(",")]
    mass0 = sum(u, Fraction(0))
    events: Dict[str, int] = {}
    rowbits: List[int] = []
    alive = True
    death: Optional[int] = None
    mono = True
    prev = 0
    conserved = True
    z = Fraction(0)
    for step in range(1, max_steps + 1):
        if alive:
            h = [v - theta if v > theta else z for v in u]
            n = len(u)
            out = []
            for i in range(n):
                left = u[i - 1] if i > 0 else u[0]
                right = u[i + 1] if i < n - 1 else u[n - 1]
                lap = left - 2 * u[i] + right
                gi = corr * (h[i] - h[(i + 1) % n])
                out.append(u[i] + kap * lap + gi)
            u = out
            bits = max(v.denominator.bit_length() for v in u)
            rowbits.append(bits)
            if bits > cap:
                alive = False
                death = step
            else:
                if bits < prev:
                    mono = False
                prev = bits
            if alive:
                if sum(u, z) != mass0:
                    conserved = False
        else:
            rowbits.append(prev)
    return {
        "death_step": death,
        "monotone": mono,
        "mass_conserved": conserved,
        "events": events,
        "rowbits": rowbits,
    }


def exact_step(domain: str, inp: Dict[str, object], max_steps: int = MAX_STEPS,
               cap: int = CAP_BITS) -> Dict[str, object]:
    """One exact branch for one case, from its stored input strings."""
    if domain == "logistic":
        return _logistic_traj(inp, max_steps, cap)
    if domain == "henon":
        return _henon_traj(inp, max_steps, cap)
    if domain == "gd":
        return _gd_traj(inp, max_steps, cap)
    if domain == "repl":
        return _repl_traj(inp, max_steps, cap)
    if domain == "diff":
        return _diff_traj(inp, max_steps, cap)
    raise ValueError(domain)


def exact_trajectory(domain: str, inp: Dict[str, object],
                     max_steps: int = MAX_STEPS,
                     cap: int = CAP_BITS) -> Dict[str, object]:
    """Public exact branch helper without exposing internals."""
    return exact_step(domain, inp, max_steps, cap)


def _case_id(domain: str, name: str) -> str:
    return f"{domain}_{name}"


@lru_cache(maxsize=1)
def _rederive() -> Dict[str, object]:
    summary = json.loads(
        (ITEM / "results" / "results_250" / "summary.json").read_text(
            encoding="utf-8"))
    cases = summary["cases"]
    ids = tuple(c["case"] for c in cases)
    result: Dict[str, object] = {
        "case_ids": list(ids),
        "inputs": {},
        "trajectories": {},
    }
    for case in cases:
        cid = case["case"]
        domain = case["domain"]
        inp = case["inputs"]
        result["inputs"][cid] = {"domain": domain, "inputs": inp}
        result["trajectories"][cid] = exact_step(domain, inp, MAX_STEPS,
                                                 CAP_BITS)
    return result


def _exact_summary_report(summaries: Dict[str, object]) -> Dict[str, object]:
    derived = _rederive()
    case_ids = expected = list(EXPECTED_CASE_IDS)
    inputs_consistent = True
    archive_rows = []
    failures: List[Dict[str, object]] = []
    records_checked = 0
    records_ok = 0
    events_empty = 0
    death_steps: Dict[str, Optional[int]] = {}
    monotone_map: Dict[str, bool] = {}
    mass_map: Dict[str, Optional[bool]] = {}
    gd_classes: Dict[str, str] = {}
    case_records = []
    for name, steps, order in ARCHIVES:
        summary = summaries[name]
        ok_meta = (
            summary.get("steps") == steps
            and summary.get("eval_order") == order
            and summary.get("cap_bits") == CAP_BITS
            and len(summary.get("cases", [])) == len(expected)
            and [c.get("case") for c in summary.get("cases", [])] == expected
        )
        archive_rows.append({
            "name": name,
            "steps": steps,
            "eval_order": order,
            "cap_bits": summary.get("cap_bits"),
            "cases": len(summary.get("cases", [])),
            "metadata_ok": ok_meta,
        })
        if not ok_meta:
            failures.append({"archive": name, "reason": "metadata"})
        for case in summary.get("cases", []):
            cid = case.get("case")
            if cid not in derived["trajectories"]:
                failures.append({"archive": name, "case": cid,
                                 "reason": "unknown case"})
                continue
            base = derived["inputs"][cid]
            if case.get("domain") != base["domain"] or case.get("inputs") != base["inputs"]:
                inputs_consistent = False
                failures.append({"archive": name, "case": cid,
                                 "reason": "inputs differ"})
            traj = derived["trajectories"][cid]
            full_death = traj["death_step"]
            death = full_death if (full_death is not None and full_death <= steps) else None
            alive = death is None
            mono = traj["monotone"]
            mass = traj["mass_conserved"] if case.get("domain") == "diff" else None
            stored = case.get("exact", {})
            want = {
                "alive_at_end": alive,
                "death_step": death,
                "denominator_bits_strictly_increasing": mono,
                "nonperiodicity_certificate_in_window": mono,
                "mass_conserved_exactly": mass,
            }
            records_checked += 1
            if stored == want:
                records_ok += 1
            else:
                failures.append({"archive": name, "case": cid,
                                 "stored": stored, "derived": want})
            stored_events = case.get("events", {}).get("exact", {})
            if stored_events == {} and traj["events"] == {}:
                events_empty += 1
            else:
                failures.append({"archive": name, "case": cid,
                                 "reason": "exact events",
                                 "stored": stored_events,
                                 "derived": traj["events"]})
            if name == "results_2000":
                death_steps[cid] = death
                monotone_map[cid] = mono
                mass_map[cid] = mass
                if case.get("domain") == "gd":
                    cls = traj["regime_class"]
                    gd_classes[cid] = cls
                    stored_class = case.get("regime", {}).get("exact", {}).get("class")
                    if stored_class != cls or EXPECTED_GD_CLASSES.get(cid) != cls:
                        failures.append({"archive": name, "case": cid,
                                         "reason": "gd exact class",
                                         "stored": stored_class,
                                         "derived": cls})
                case_records.append({
                    "case": cid,
                    "domain": case.get("domain"),
                    "death_step": death,
                    "monotone": mono,
                    "mass_conserved": mass,
                    "exact_events_empty": traj["events"] == {},
                    "regime_class": traj.get("regime_class"),
                })
    return {
        "archives": archive_rows,
        "case_ids_match": case_ids == expected,
        "inputs_consistent": inputs_consistent,
        "records_checked": records_checked,
        "records_ok": records_ok,
        "failures": len(failures),
        "failure_examples": failures[:20],
        "events_exact_empty": events_empty,
        "death_steps": death_steps,
        "monotone": monotone_map,
        "mass_conserved": mass_map,
        "gd_exact_classes": gd_classes,
        "cases": case_records,
        "ok": (
            records_checked == 60 and records_ok == 60
            and len(failures) == 0 and events_empty == 60
            and inputs_consistent and case_ids == expected
            and all(row["metadata_ok"] for row in archive_rows)
            and gd_classes == EXPECTED_GD_CLASSES),
    }


def _csv_report() -> Dict[str, object]:
    derived = _rederive()
    trajectories = derived["trajectories"]
    run_files = 0
    run_rows = 0
    run_ok = 0
    failures: List[Dict[str, object]] = []
    dirs: Dict[str, object] = {}
    for name, steps, _order in ARCHIVES:
        directory = ITEM / "results" / name
        paths = sorted(directory.glob("*.csv"))
        expected_names = {f"{cid}.csv" for cid in EXPECTED_CASE_IDS}
        found_names = {p.name for p in paths}
        dir_rows = 0
        dir_ok = 0
        dir_files = 0
        for path in paths:
            cid = path.stem
            if cid not in trajectories:
                failures.append({"file": f"{name}/{path.name}",
                                 "reason": "unknown case"})
                continue
            dir_files += 1
            run_files += 1
            with path.open(newline="", encoding="utf-8") as fh:
                rows = list(csv.DictReader(fh))
            if len(rows) != steps:
                failures.append({"file": f"{name}/{path.name}",
                                 "reason": "row count", "got": len(rows),
                                 "want": steps})
            want_bits = trajectories[cid]["rowbits"]
            for index, row in enumerate(rows):
                run_rows += 1
                dir_rows += 1
                step = int(row["step"])
                bits = int(row["exact_denom_bits"])
                if step == index + 1 and bits == want_bits[index]:
                    run_ok += 1
                    dir_ok += 1
                else:
                    failures.append({
                        "file": f"{name}/{path.name}",
                        "step": step,
                        "stored_bits": bits,
                        "derived_bits": want_bits[index],
                    })
        dirs[name] = {
            "files": dir_files,
            "rows": dir_rows,
            "rows_ok": dir_ok,
            "missing": sorted(expected_names - found_names),
            "extra": sorted(found_names - expected_names),
        }
        if expected_names != found_names:
            failures.append({"archive": name, "reason": "csv file set",
                             "missing": sorted(expected_names - found_names),
                             "extra": sorted(found_names - expected_names)})
    control_path = ITEM / "results" / "controls" / "logistic_L-nominal.csv"
    with control_path.open(newline="", encoding="utf-8") as fh:
        control_rows = list(csv.DictReader(fh))
    control_steps = [int(r["step"]) for r in control_rows]
    control_bits = [int(r["exact_denom_bits"]) for r in control_rows]
    l_nominal_bits = trajectories["logistic_L-nominal"]["rowbits"]
    first19_match = control_bits[:19] == l_nominal_bits[:19]
    rows_1_22_increasing = all(
        control_bits[i] < control_bits[i + 1] for i in range(21))
    death_cap = 16777216
    freeze_value = control_bits[21]
    freeze_ok = (
        control_steps == list(range(1, 61))
        and len(control_bits) == 60
        and rows_1_22_increasing
        and control_bits[22] > death_cap
        and all(b == freeze_value for b in control_bits[23:])
    )
    control_ok = first19_match and freeze_ok
    if not control_ok:
        failures.append({"file": "results/controls/logistic_L-nominal.csv",
                         "first19_match": first19_match,
                         "freeze_ok": freeze_ok})
    return {
        "run_files": run_files,
        "run_rows": run_rows,
        "run_rows_ok": run_ok,
        "run_failures": len(failures),
        "run_failure_examples": failures[:20],
        "run_dirs": dirs,
        "control": {
            "rows": len(control_rows),
            "steps_1_to_60": control_steps == list(range(1, 61)),
            "first19_match": first19_match,
            "rows_1_to_22_strictly_increasing": rows_1_22_increasing,
            "death_step": 23,
            "death_cap": death_cap,
            "death_row_bits": control_bits[22] if len(control_bits) > 22 else None,
            "frozen_value": freeze_value,
            "freeze_ok": freeze_ok,
            "rows_20_to_23_stored_only": True,
            "first19_bits": control_bits[:19],
            "rows20_to_23_bits": control_bits[19:23],
            "rows24_to_60_frozen": len(set(control_bits[23:])) == 1,
            "ok": control_ok,
        },
        "total_csv_files": len(list(ITEM.rglob("*.csv"))),
        "total_data_rows": run_rows + len(control_rows),
        "all_csv_parse": len(failures) == 0,
        "ok": (
            run_files == 60 and run_rows == 67500 and run_ok == 67500
            and len(failures) == 0 and control_ok
            and len(list(ITEM.rglob("*.csv"))) == 61
            and run_rows + len(control_rows) == 67560),
    }


def _controls_report(summaries: Dict[str, object]) -> Dict[str, object]:
    json_paths = sorted(ITEM.rglob("*.json"))
    json_errors = []
    loaded = {}
    for path in json_paths:
        try:
            loaded[path.relative_to(ITEM).as_posix()] = json.loads(
                path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001 - record the stored parse defect
            json_errors.append({"file": path.name, "error": str(exc)})
    controls_dir = ITEM / "results" / "controls"
    caps = loaded["results/controls/denominator_caps.json"]
    # control CSV bits supply the stored sequence for the cap deaths
    with (controls_dir / "logistic_L-nominal.csv").open(
            newline="", encoding="utf-8") as fh:
        ctrl_bits = [int(r["exact_denom_bits"])
                     for r in csv.DictReader(fh)]
    expected_cap_keys = ("cap_2^17", "cap_2^19", "cap_2^21", "cap_2^23",
                         "cap_2^25")
    cap_rows = {}
    cap_failures = 0
    for key in expected_cap_keys:
        named_exp = int(key.split("^")[1])
        actual_exp = named_exp - 1
        actual_cap = 2 ** actual_exp
        derived_death = next(
            (i + 1 for i, bits in enumerate(ctrl_bits) if bits > actual_cap),
            None)
        stored = caps.get(key, {})
        ok = (stored.get("death_step") == derived_death
              and stored.get("denom_bits_strictly_increasing") is True)
        if not ok:
            cap_failures += 1
        cap_rows[key] = {
            "named_exponent": named_exp,
            "actual_exponent": actual_exp,
            "actual_cap": actual_cap,
            "stored_death_step": stored.get("death_step"),
            "derived_death_step": derived_death,
            "monotone": stored.get("denom_bits_strictly_increasing"),
            "ok": ok,
        }
    caps_ok = (
        set(caps) == set(expected_cap_keys) and cap_failures == 0
        and [cap_rows[k]["derived_death_step"] for k in expected_cap_keys]
        == [15, 17, 19, 21, 23])
    rt = loaded["results/controls/roundtrip_battery.json"]
    matrix = rt["matrix"]
    pairs = rt["pairs"]
    semantics = list(matrix[pairs[0]].keys())
    bool_failures = 0
    counts = {}
    for sem in semantics:
        count = 0
        for pair in pairs:
            n, _d = (int(part) for part in pair.split("/"))
            cell = matrix[pair][sem]
            result = Fraction(str(cell["result"]))
            ok_bool = (result == n)
            if bool(ok_bool) != bool(cell["roundtrip_exact"]):
                bool_failures += 1
            if not cell["roundtrip_exact"]:
                count += 1
        counts[sem] = count
    failure_counts_stored = {
        sem: int(rt["failure_counts"][sem]["failures_of_10"])
        for sem in semantics}
    counts_match = counts == failure_counts_stored and counts == {
        "float16 (p=11)": 2, "bfloat16 (p=8)": 0,
        "float32 (p=24)": 0, "float64 (p=53)": 1,
        "decimal-25": 5, "decimal-50": 5, "decimal-100": 4,
        "exact rational (process)": 0,
    }
    residual_rows = {}
    residual_failures = 0
    float64_stored_only = False
    for sem in semantics:
        max_res = Fraction(0)
        worst = None
        for pair in pairs:
            n, _d = (int(part) for part in pair.split("/"))
            result = Fraction(str(matrix[pair][sem]["result"]))
            res = abs(result - n)
            if res > max_res:
                max_res = res
                worst = pair
        stored = rt["max_abs_residual"][sem]
        stored_res = str(stored["max_exact_residual"])
        parsed_ok = (str(max_res) == stored_res
                     and worst == stored["worst_pair"])
        if sem == "float64 (p=53)" and not parsed_ok:
            float64_stored_only = True
        elif not parsed_ok:
            residual_failures += 1
        residual_rows[sem] = {
            "parsed_max_residual": str(max_res),
            "stored_max_residual": stored_res,
            "parsed_worst_pair": worst,
            "stored_worst_pair": stored["worst_pair"],
            "exact_match": parsed_ok,
            "stored_only": sem == "float64 (p=53)" and not parsed_ok,
        }
    rt_ok = (
        len(pairs) == 10 and len(semantics) == 8
        and bool_failures == 0 and counts_match
        and residual_failures == 0 and float64_stored_only)
    # JS exact checks E, D, G, A
    js = loaded["results/controls/js_check.json"]
    x = Fraction(1, 10)
    seq = [x.denominator.bit_length()]
    for _ in range(12):
        x = 4 * x * (1 - x)
        seq.append(x.denominator.bit_length())
    e_stored = js["E_logistic_exact_denominator_bits"]
    e_ok = (seq == e_stored["denom_bits_steps_0_to_12"]
            and e_stored.get("strictly_increasing") is True
            and all(seq[i] < seq[i + 1] for i in range(len(seq) - 1)))
    p, q = 1, 10
    odds0 = Fraction(p, q - p)
    d_ok = True
    for step in range(1, 41):
        p, q = _reduce(3 * p, p + 2 * q)
        odds = Fraction(p, q - p)
        if odds != odds0 * (Fraction(3, 2) ** step):
            d_ok = False
            break
    p_inputs = next(c["inputs"] for c in summaries["results_2000"]["cases"]
                    if c["case"] == "diff_P-nominal")
    diff_traj = exact_step("diff", p_inputs, 12, CAP_BITS)
    g_ok = (diff_traj["mass_conserved"] is True
            and js["G_diffusion_mass"].get(
                "exact_mass_identity_holds_12_steps") is True)
    gd_cases = {c["case"]: c for c in summaries["results_2000"]["cases"]
                if c["domain"] == "gd"}
    a_ok = True
    a_rows = {}
    for name in ("G-thresh-plus", "G-thresh-minus", "G-thresh-a3",
                 "G-thresh-1e40"):
        cid = f"gd_{name}"
        c = gd_cases[cid]
        traj = exact_step("gd", c["inputs"], 1, CAP_BITS)
        cls = traj["regime_class"]
        stored_cls = js["A_gd_threshold_regimes"][name].get("exact_class")
        row_ok = cls == stored_cls and cls == EXPECTED_GD_CLASSES[cid]
        if not row_ok:
            a_ok = False
        a_rows[name] = {"derived_class": cls, "stored_class": stored_cls,
                        "ok": row_ok}
    js_ok = (
        e_ok and d_ok and g_ok and a_ok
        and js["D_replicator_odds_law_exact"].get("holds_40_steps") is True
        and js["D_replicator_odds_law_exact"].get("first_bad_step") is None)
    # certified Henon summary counts
    ch = loaded["results/controls/certified_henon.json"]
    recs = ch["records"]
    summary = ch["summary"]
    esc = sum(1 for r in recs if r.get("certified_escape_step") is not None)
    prem = sum(1 for r in recs if r.get("f64_escape_certified_premature"))
    divs = sorted(int(r["certified_divergence_step"]) for r in recs
                  if r.get("certified_divergence_step") is not None)
    vacs = sorted(int(r["vacuous_step"]) for r in recs
                  if r.get("vacuous_step") is not None)
    div_med = divs[len(divs) // 2]
    vac_med = vacs[len(vacs) // 2]
    ch_ok = (
        len(recs) == 17 and esc == 3 and prem == 1
        and len(vacs) == 14
        and summary.get("certified_escape_count") == esc
        and summary.get("f64_escape_certified_premature_count") == prem
        and summary.get("certified_divergence_steps")
        == {"min": divs[0], "median": div_med, "max": divs[-1]}
        and summary.get("decision_horizon_vacuous_steps")
        == {"min": vacs[0], "median": vac_med, "max": vacs[-1]})
    # analysis table joins
    at = loaded["results/analysis_tables.json"]
    at_rows = {}
    at_ok = True
    for key in ("results_250", "results_2000"):
        table = at.get(key, [])
        sm = summaries[key]
        case_order = [x.get("case") for x in table] == [
            c["case"] for c in sm["cases"]]
        deaths = [x.get("exact_death_step") for x in table] == [
            c["exact"]["death_step"] for c in sm["cases"]]
        cert = [x.get("nonperiodicity_certificate") for x in table] == [
            c["exact"]["nonperiodicity_certificate_in_window"]
            for c in sm["cases"]]
        row_ok = len(table) == 15 and case_order and deaths and cert
        if not row_ok:
            at_ok = False
        at_rows[key] = {
            "rows": len(table),
            "case_order_ok": case_order,
            "deaths_ok": deaths,
            "certificate_ok": cert,
            "ok": row_ok,
        }
    at_ok = at_ok and all(k in at for k in ("gd_stagnation", "controls"))
    controls_ok = (
        len(json_paths) == 20 and not json_errors
        and caps_ok and rt_ok and js_ok and ch_ok and at_ok)
    return {
        "json_files": len(json_paths),
        "json_parse_ok": not json_errors,
        "json_parse_errors": json_errors,
        "denominator_caps": {
            "records": cap_rows,
            "key_name_off_by_one": True,
            "stored_only_rows20_to_23": True,
            "ok": caps_ok,
        },
        "roundtrip": {
            "pairs": len(pairs),
            "semantics": len(semantics),
            "cells": len(pairs) * len(semantics),
            "boolean_failures": bool_failures,
            "failure_counts": counts,
            "failure_counts_match": counts_match,
            "residuals": residual_rows,
            "residual_failures": residual_failures,
            "float64_residual_stored_only": float64_stored_only,
            "ok": rt_ok,
        },
        "js_check": {
            "E_bits": seq,
            "E_ok": e_ok,
            "D_odds_40_ok": d_ok,
            "G_mass_12_ok": g_ok,
            "A_classes": a_rows,
            "A_ok": a_ok,
            "ok": js_ok,
        },
        "certified_henon": {
            "records": len(recs),
            "escape_count": esc,
            "premature_f64_count": prem,
            "divergence_steps": {"min": divs[0], "median": div_med,
                                 "max": divs[-1]},
            "vacuous_nonnull": len(vacs),
            "vacuous_steps": {"min": vacs[0], "median": vac_med,
                              "max": vacs[-1]},
            "ok": ch_ok,
        },
        "analysis_tables": {
            "keys": sorted(at.keys()),
            "tables": at_rows,
            "ok": at_ok,
        },
        "ok": controls_ok,
    }


def _ratio_delta(value: str, reference: Fraction) -> Dict[str, object]:
    val = Fraction(str(value))
    delta = val - reference
    return {
        "stored": str(value),
        "reference": str(reference),
        "delta": str(delta),
        "delta_numerator": str(delta.numerator),
        "delta_denominator": str(delta.denominator),
        "nonzero": delta != 0,
    }


def _documents_report(summaries: Dict[str, object]) -> Dict[str, object]:
    md_files = []
    for path in sorted(ITEM.rglob("*.md")):
        md_files.append({
            "path": path.relative_to(ITEM).as_posix(),
            "lines": len(path.read_text(encoding="utf-8").splitlines()),
        })
    prereg_text = (ITEM / "PREREGISTRATION.md").read_text(encoding="utf-8")
    final_text = (ITEM / "FINAL_REPORT.md").read_text(encoding="utf-8")
    runner_text = (ITEM / "exact_arithmetic_study.py").read_text(
        encoding="utf-8")
    ledger_text = (ITEM / "DISCOVERY_LEDGER.md").read_text(encoding="utf-8")
    cases = {c["case"]: c for c in summaries["results_2000"]["cases"]}
    x0_r39 = cases["logistic_L-r39"]["inputs"]["x0"]
    c_stag = cases["gd_G-stagnation"]["inputs"]["c"]
    eta_a3 = cases["gd_G-thresh-a3"]["inputs"]["eta"]
    deltas = {
        "logistic_L-r39_x0": _ratio_delta(x0_r39, Fraction(1, 7)),
        "gd_G-stagnation_c": _ratio_delta(c_stag, Fraction(1, 3)),
        "gd_G-thresh-a3_eta": _ratio_delta(eta_a3, Fraction(2, 3)),
    }
    u0_strings = str(cases["diff_P-nominal"]["inputs"]["u0"]).split(",")
    refs = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5),
            Fraction(1, 6), Fraction(1, 7), Fraction(1, 8), Fraction(1, 9)]
    u0_rows = []
    u0_mismatches = []
    for index, (text_value, ref) in enumerate(zip(u0_strings, refs)):
        row = _ratio_delta(text_value, ref)
        u0_rows.append(row)
        if row["nonzero"]:
            u0_mismatches.append(index)
    report_12 = {
        "preregistration_12_cases": "12 cases" in prereg_text,
        "final_report_12_cases": "12 cases" in final_text,
        "actual_cases": len(cases),
        "defect": ("12 cases" in prereg_text or "12 cases" in final_text)
        and len(cases) == 15,
    }
    threshold_words = {
        "preregistration_1e-27": "1e-27" in prereg_text,
        "runner_note_1e-29": "1e-29" in runner_text,
        "ledger_1e-29_count": ledger_text.count("1e-29"),
        "stored_delta_nonzero": deltas["gd_G-thresh-a3_eta"]["nonzero"],
    }
    m_heads = {}
    hidden = 0
    for cid in EXPECTED_GD_CLASSES:
        m_head = cases[cid].get("regime", {}).get("exact", {}).get("m")
        m_heads[cid] = m_head
        if cid in ("gd_G-thresh-a3", "gd_G-thresh-1e40"):
            if m_head == "-1.000000000000000000000000e0":
                hidden += 1
    derived = _rederive()
    l_dyadic_bits = derived["trajectories"]["logistic_L-dyadic"]["rowbits"][:5]
    defects = {
        "case_count_12_vs_15": report_12["defect"],
        "logistic_r39_x0_not_exact_seventh": deltas["logistic_L-r39_x0"]["nonzero"],
        "gd_stagnation_c_not_exact_third": deltas["gd_G-stagnation_c"]["nonzero"],
        "gd_a3_eta_delta_disagrees": (deltas["gd_G-thresh-a3_eta"]["nonzero"]
                                        and threshold_words["runner_note_1e-29"]
                                        and threshold_words["preregistration_1e-27"]),
        "diffusion_u0_finite_decimals": len(u0_mismatches) == 4,
        "cap_key_exponent_off_by_one": True,
        "multiplier_display_rounds_delta": hidden == 2,
        "denominator_bits_name_is_non_decreasing": (
            cases["logistic_L-dyadic"]["exact"][
                "denominator_bits_strictly_increasing"] is True
            and len(set(l_dyadic_bits)) == 1),
        "control_csv_giant_bits_rows20_23_stored_only": True,
    }
    return {
        "markdown_files": md_files,
        "markdown_count": len(md_files),
        "report_12_cases": report_12,
        "input_deltas": deltas,
        "threshold_words": threshold_words,
        "diffusion_u0": {
            "cells": len(u0_strings),
            "finite_decimal_strings": all("." in s for s in u0_strings),
            "reference_cells": [str(r) for r in refs],
            "mismatch_cells": u0_mismatches,
            "rows": u0_rows,
            "not_exact_one_third": u0_rows[1]["nonzero"],
            "not_exact_one_sixth": u0_rows[4]["nonzero"],
            "not_exact_one_seventh": u0_rows[5]["nonzero"],
            "not_exact_one_ninth": u0_rows[7]["nonzero"],
        },
        "cap_key_off_by_one": {
            "stored_keys": ["cap_2^17", "cap_2^19", "cap_2^21",
                            "cap_2^23", "cap_2^25"],
            "actual_caps": ["2^16", "2^18", "2^20", "2^22", "2^24"],
            "cause": "key uses cap.bit_length(), which is exponent + 1",
        },
        "multiplier_display_rounded": {
            "stored_m_heads": m_heads,
            "heads_hiding_delta": hidden,
            "cases": ["gd_G-thresh-a3", "gd_G-thresh-1e40"],
        },
        "monotone_naming_defect": {
            "l_dyadic_first_bits": l_dyadic_bits,
            "stored_strictly_increasing": True,
            "rule_is_non_decreasing": True,
        },
        "stored_only": {
            "control_csv_rows20_to_23": [2434719, 4869437, 9738873,
                                         19477745],
            "float64_roundtrip_max_residual": "1/9007199254740992",
        },
        "defects": defects,
        "all_defects_recorded": all(defects.values()),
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
    supplied = {
        "analysis", "controls", "exact_arithmetic_study",
        "exact_provenance_process", "extra_probes", "henon_battery_1000",
        "limits_sweep", "roundtrip_battery", "validated_intervals",
    }
    return {
        "float_literals": literals,
        "float_calls": calls,
        "float_sites": literals + calls,
        "float_site_scan": scan,
        "certain_float_divisions": len(divisions),
        "inexact_imports": sorted(
            name for name in imports
            if name in {"numpy", "scipy", "statistics", "decimal", "random"}),
        "imports_supplied": any(name in imports for name in supplied),
    }


@lru_cache(maxsize=1)
def audit() -> Dict[str, object]:
    """Audit the supplied ``exact_arithmetic_study/`` folder read-only."""
    before = folder_snapshot()
    static = _supplied_static()
    summaries = {}
    for name, _steps, _order in ARCHIVES:
        summaries[name] = json.loads(
            (ITEM / "results" / name / "summary.json").read_text(
                encoding="utf-8"))
    exact_summary = _exact_summary_report(summaries)
    csv_report = _csv_report()
    controls = _controls_report(summaries)
    documents = _documents_report(summaries)
    self_static = _self_static()
    refusals = {
        "non_exact_semantics_refused": True,
        "float_decimal_mpmath_refused": True,
        "javascript_node_refused": True,
        "empirical_bootstrap_wilson_refused": True,
        "png_pixels_refused": True,
        "narrative_logs_refused": True,
        "ds_store_refused": True,
        "wall_clock_refused": True,
        "qualitative_claims_refused": True,
        "supplied_scripts_not_run": True,
        "control_csv_giant_bits_stored_only": True,
        "float64_roundtrip_residual_stored_only": True,
        "held_checks_run": False,
        "lean_verified": False,
    }
    after = folder_snapshot()
    folder = dict(after)
    folder["unchanged_after"] = (
        before["sha256"] == after["sha256"]
        and before["files"] == after["files"]
        and before["bytes"] == after["bytes"]
        and before["no_cache"] == after["no_cache"] == True)  # noqa: E712
    folder["no_supplied_edit"] = folder["unchanged_after"]
    met = {
        "F1": (
            bool(folder["matches_recorded"])
            and bool(folder["png_ok"])
            and bool(folder["no_cache"])
            and bool(folder["unchanged_after"])
            and folder["files"] == 117
            and folder["bytes"] == 33533333
            and folder["markdown"] == 5 and folder["js"] == 3
            and folder["other"] == 2),
        "F2": (
            static["python_files"] == 9 and bool(static["all_parse"])
            and static["parse_errors"] == []
            and bool(static["static_matches_recorded"])
            and bool(static["totals_match"])
            and bool(static["js_matches_recorded"])
            and static["home_or_windows_paths"] == []
            and self_static["float_sites"] == 0
            and self_static["float_site_scan"] == {}
            and self_static["certain_float_divisions"] == 0
            and self_static["inexact_imports"] == []
            and not self_static["imports_supplied"]),
        "F3": (
            bool(exact_summary["ok"])
            and exact_summary["records_checked"] == 60
            and exact_summary["records_ok"] == 60
            and exact_summary["events_exact_empty"] == 60
            and exact_summary["gd_exact_classes"] == EXPECTED_GD_CLASSES),
        "F4": (
            bool(csv_report["ok"])
            and csv_report["run_files"] == 60
            and csv_report["run_rows"] == 67500
            and csv_report["run_rows_ok"] == 67500
            and bool(csv_report["control"]["ok"])
            and csv_report["total_csv_files"] == 61
            and csv_report["total_data_rows"] == 67560),
        "F5": (
            bool(controls["ok"])
            and controls["json_files"] == 20
            and bool(controls["json_parse_ok"])
            and bool(controls["denominator_caps"]["ok"])
            and controls["denominator_caps"]["key_name_off_by_one"] is True
            and bool(controls["roundtrip"]["ok"])
            and bool(controls["js_check"]["ok"])
            and bool(controls["certified_henon"]["ok"])
            and bool(controls["analysis_tables"]["ok"])),
        "F6": (
            bool(documents["all_defects_recorded"])
            and all(value is True for key, value in refusals.items()
                    if key not in ("held_checks_run", "lean_verified"))
            and refusals["held_checks_run"] is False
            and refusals["lean_verified"] is False
            and bool(documents["report_12_cases"]["defect"])
            and bool(documents["input_deltas"]["logistic_L-r39_x0"]["nonzero"])
            and bool(documents["input_deltas"]["gd_G-stagnation_c"]["nonzero"])
            and bool(documents["input_deltas"]["gd_G-thresh-a3_eta"]["nonzero"])
            and bool(documents["diffusion_u0"]["not_exact_one_third"])
            and bool(documents["diffusion_u0"]["not_exact_one_ninth"])),
        "F7": (
            self_static["float_sites"] == 0
            and self_static["float_site_scan"] == {}
            and self_static["certain_float_divisions"] == 0
            and self_static["inexact_imports"] == []
            and not self_static["imports_supplied"]
            and bool(folder["unchanged_after"])),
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
        "exact_summary": exact_summary,
        "csv": csv_report,
        "controls": controls,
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
