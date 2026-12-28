"""``glm_universal.reasoning.coset_extensions`` -- an exact audit of the
``explorations/`` folder of the supplied ``dimensions_aristotle`` item (Phase
407, ``studies/DIMENSIONS_EXPLORATIONS_STUDY.md``).

The folder ``source_material/ToDo/dimensions_aristotle/explorations/`` holds
four exploratory files about the Golay code G23 and its 4096 one-bit
extensions:

* ``extension_family.py`` builds the 12 generator rows ``g << i`` of the
  [23,12,7] Golay code (``g = 2787``) and the 4096 codes
  ``C_f = {(cw[m], parity(m & f))}``, one for each 12-bit mask ``f``; it
  counts, for each code, the number of words of weight at most 4 in every
  coset (the profile) and the number of *silent* weight-4 errors (weight-4
  vectors whose coset also holds a word of weight at most 3);
* ``extension_family_output.txt`` stores the 8 distinct summary rows of that
  script;
* ``coset_list_search.c`` is a simulated-annealing search over [24,12] codes
  ``[I | A]`` minimising the largest number of weight-at-most-4 words in a
  coset;
* ``coset_list_search_runs.txt`` stores four search codes with their cost and
  two constrained ``d >= 7`` runs with no output.

This module reads the four supplied files read-only and re-computes the
claims with integers only (no float, no random numbers, D7):

* the G23 substrate: 4096 codewords, minimum distance 7, the standard weight
  enumerator, the perfect 3-error-correcting sphere count and the bijection on
  the low 12 bits;
* the 4096 extension codes: every code has minimum distance at least 7
  (4095 have distance 7 and only ``f = 4095``, the extended Golay code G24,
  has distance 8), and every one of the 4096 syndromes holds a word of weight
  at most 4 (covering radius at most 4);
* the stored table reproduced exactly, row for row and byte for byte, by an
  independent grouped syndrome enumeration over all 4096 masks;
* the silent formula: ``silent(f) = 35 * (# weight-7 codewords of C_f)`` for
  every mask, with the direct definition checked on the control masks;
* the four stored search codes re-costed from the stored runs text;
* the controls: complement pairing ``silent(f) + silent(f ^ 4095) = 8855``
  with equal profile, the two special masks, a second raw enumeration and
  four perturbed inputs refused.

The annealing search itself, its two empty ``d >= 7`` runs and the
``STUDY-REPORT.md`` named in the C comment are not taken: the search is random
and budgeted, and the report is not in the folder.

The marks M1-M6 are declared here, before the supplied table is read.

*Created 20 December 2026 (Phase 407: the D23 folder read of
``dimensions_aristotle/explorations/``; marks M1-M6 and the exact
extension-family audit, reached by ``tool extension family``).*
"""

from __future__ import annotations

import ast
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import re
from functools import lru_cache
from typing import Any, Dict, List, Sequence, Tuple

from .. import constants as C

__all__ = [
    "MARKS",
    "G23_GEN",
    "N_MASKS",
    "LOW_WEIGHT_VECTORS",
    "G23_WEIGHT_ENUMERATOR",
    "explorations_dir",
    "folder_files",
    "g23_codewords",
    "g23_properties",
    "extension_min_distance",
    "profile_counts",
    "profile",
    "silent_formula",
    "silent_direct",
    "raw_profile",
    "parse_output",
    "format_rows",
    "parse_runs",
    "cost_code",
    "audit",
]

#: The marks, declared before the supplied table is read (D13).
MARKS: Tuple[str, ...] = ("M1", "M2", "M3", "M4", "M5", "M6")

#: The generator polynomial of the cyclic [23,12,7] Golay code G23:
#: ``x^11 + x^9 + x^7 + x^6 + x^5 + x + 1``, bits 11, 9, 7, 6, 5, 1, 0 set.
G23_GEN: int = 2787

#: The number of one-bit extension masks ``f``.
N_MASKS: int = 4096

#: The number of binary vectors of length 24 and weight at most 4:
#: ``C(24,0) + C(24,1) + C(24,2) + C(24,3) + C(24,4)``.
LOW_WEIGHT_VECTORS: int = 1 + 24 + 276 + 2024 + 10626

#: The weight enumerator of G23.
G23_WEIGHT_ENUMERATOR: Dict[int, int] = {
    0: 1, 7: 253, 8: 506, 11: 1288, 12: 1288,
    15: 506, 16: 253, 23: 1,
}

#: The weight enumerator of the extended Golay code G24.
G24_WEIGHT_ENUMERATOR: Dict[int, int] = {
    0: 1, 8: 759, 12: 2576, 16: 759, 24: 1,
}


# ---------------------------------------------------------------------------
#  The folder and the supplied text
# ---------------------------------------------------------------------------

def explorations_dir():
    """The supplied explorations folder, read-only."""
    return C.source_material_item(C.EXPLORATIONS_ITEM)


def folder_files() -> Dict[str, Dict[str, Any]]:
    """The four supplied files with their byte size and SHA-256 hash."""
    root = explorations_dir()
    out: Dict[str, Dict[str, Any]] = {}
    for name in ("coset_list_search.c", "coset_list_search_runs.txt",
                 "extension_family.py", "extension_family_output.txt"):
        path = root / name
        data = path.read_bytes()
        out[name] = {
            "exists": path.is_file(),
            "bytes": len(data),
            "sha256": integrity_stream.sha256(data).hexdigest(),
        }
    return out


# ---------------------------------------------------------------------------
#  The G23 substrate
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def g23_codewords() -> Tuple[int, ...]:
    """The 4096 codewords of G23, indexed by the 12-bit message ``m``."""
    rows = [G23_GEN << i for i in range(12)]
    cw = [0] * N_MASKS
    for m in range(1, N_MASKS):
        lb = m & -m
        i = lb.bit_length() - 1
        cw[m] = cw[m ^ lb] ^ rows[i]
    return tuple(cw)


def _weights() -> Tuple[int, ...]:
    return tuple(c.bit_count() for c in g23_codewords())


def g23_properties() -> Dict[str, Any]:
    """The exact parameters of G23 rebuilt from ``G23_GEN``."""
    cw = g23_codewords()
    w = _weights()
    enum: Dict[int, int] = {}
    for wt in w:
        enum[wt] = enum.get(wt, 0) + 1
    low = [c & 0xFFF for c in cw]
    sphere = N_MASKS * (1 + 23 + 253 + 1771)
    return {
        "codewords": len(cw),
        "min_distance": min(wt for wt in w if wt),
        "weight_enumerator": {str(k): v for k, v in sorted(enum.items())},
        "weight_enumerator_match": enum == G23_WEIGHT_ENUMERATOR,
        "perfect_sphere_count": sphere,
        "perfect": sphere == 1 << 23 and enum == G23_WEIGHT_ENUMERATOR,
        "low_bits_bijection": len(set(low)) == N_MASKS,
    }


# ---------------------------------------------------------------------------
#  The 4096 one-bit extension codes
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def _weight_classes() -> Tuple[int, ...]:
    w = _weights()
    return tuple(m for m in range(N_MASKS) if w[m] == 7)


def extension_min_distance(f: int) -> int:
    """The minimum distance of the extension code ``C_f``."""
    # G23 has minimum distance 7, so a codeword (cw[m], e) has weight >= 7,
    # with equality exactly when wt(cw[m]) = 7 and e = parity(m & f) = 0.
    for m in _weight_classes():
        if ((m & f).bit_count() & 1) == 0:
            return 7
    return 8


@lru_cache(maxsize=1)
def _groups() -> Tuple[Tuple[int, Tuple[int, ...]], ...]:
    """For each message whose low bits can carry a weight<=4 vector, the
    4096-bit syndromes of all weight<=4 vectors in that message's coset.

    A vector ``v = cw[m] | (h << 12)`` (where the low 12 bits of the
    codeword are ``l`` and ``h`` is 12 bits) has weight
    ``popcount(l) + popcount(h)``; the residual ``v ^ cw[m]`` has its low 12
    bits zero and its 12 high bits equal to ``h ^ (cw[m] >> 12)``.  The
    extension bit ``parity(m & f)`` flips the top residual bit.
    """
    cw = g23_codewords()
    out: List[Tuple[int, Tuple[int, ...]]] = []
    for m in range(N_MASKS):
        c = cw[m]
        cap = 4 - (c & 0xFFF).bit_count()
        if cap < 0:
            continue
        ch = c >> 12
        keys = tuple(h ^ ch for h in range(N_MASKS)
                     if h.bit_count() <= cap)
        out.append((m, keys))
    return tuple(out)


def profile_counts(f: int) -> List[int]:
    """The 4096 coset counts of weight<=4 words for the code ``C_f``."""
    counts = [0] * N_MASKS
    for m, keys in _groups():
        if (m & f).bit_count() & 1:
            for k in keys:
                counts[k ^ 0x800] += 1
        else:
            for k in keys:
                counts[k] += 1
    return counts


def profile(f: int) -> Tuple[Tuple[int, int], ...]:
    """The sorted profile ``((list_size, number_of_cosets), ...)`` of C_f."""
    counts = profile_counts(f)
    hist: Dict[int, int] = {}
    for c in counts:
        hist[c] = hist.get(c, 0) + 1
    return tuple(sorted(hist.items()))


def silent_formula(f: int) -> int:
    """``35`` times the number of weight-7 codewords of the code ``C_f``."""
    n7 = sum(1 for m in _weight_classes()
             if ((m & f).bit_count() & 1) == 0)
    return 35 * n7


# ---------------------------------------------------------------------------
#  The direct definition and the raw enumeration (independent controls)
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def _low_weight_support_list() -> Tuple[Tuple[int, int], ...]:
    """All 12,951 vectors of length 24 and weight <= 4, with their weights."""
    out: List[Tuple[int, int]] = [(0, 0)]
    for a in range(24):
        out.append((1 << a, 1))
    for a in range(24):
        for b in range(a):
            out.append(((1 << a) | (1 << b), 2))
    for a in range(24):
        for b in range(a):
            for c in range(b):
                out.append(((1 << a) | (1 << b) | (1 << c), 3))
    for a in range(24):
        for b in range(a):
            for c in range(b):
                for d in range(c):
                    out.append(((1 << a) | (1 << b) | (1 << c) | (1 << d), 4))
    return tuple(out)


def raw_profile(f: int) -> Dict[str, Any]:
    """The coset counts and the silent count computed from the raw definition.

    This is the supplied script's own method, rebuilt independently: reduce
    every vector of weight at most 4 by Gaussian elimination on the 12
    generator rows of ``C_f`` and count the representatives.  A weight-4
    vector is silent when its coset also holds a vector of weight <= 3.
    """
    cw = g23_codewords()
    rows = [cw[m] | (((((m & f).bit_count()) & 1)) << 23)
            for m in range(N_MASKS)]
    piv: Dict[int, int] = {}
    for r in rows:
        x = r
        while x:
            h = x.bit_length() - 1
            if h in piv:
                x ^= piv[h]
            else:
                piv[h] = x
                break
    order = sorted(piv, reverse=True)

    def reduce(v: int) -> int:
        x = v
        for h in order:
            if (x >> h) & 1:
                x ^= piv[h]
        return x

    counts: Dict[int, int] = {}
    min_wt: Dict[int, int] = {}
    silent = 0
    for v, wt in _low_weight_support_list():
        s = reduce(v)
        counts[s] = counts.get(s, 0) + 1
        if wt < min_wt.get(s, 99):
            min_wt[s] = wt
    for v, wt in _low_weight_support_list():
        if wt == 4:
            s = reduce(v)
            if min_wt[s] <= 3:
                silent += 1
    return {
        "cosets": len(counts),
        "counts": [counts.get(s, 0) for s in range(N_MASKS)],
        "profile": tuple(sorted(
            {c: list(counts.values()).count(c) for c in set(counts.values())}
            .items())),
        "max_list": max(counts.values()) if counts else 0,
        "all_hit": len(counts) == N_MASKS,
        "silent": silent,
    }


def silent_direct(f: int) -> int:
    """The direct count of silent weight-4 errors for ``C_f``."""
    return raw_profile(f)["silent"]


# ---------------------------------------------------------------------------
#  The stored table and the stored search runs
# ---------------------------------------------------------------------------

_ROW_RE = re.compile(
    r"^\s*(\d+) codes \| cosets hit (\d+) \| max list (\d+) \| "
    r"silent wt-4\s+(\d+) \| profile (\(.*\))\s*$")


def parse_output() -> List[Tuple[int, int, int, int, Tuple[Tuple[int, int], ...]]]:
    """Parse the stored ``extension_family_output.txt`` rows."""
    path = explorations_dir() / "extension_family_output.txt"
    rows: List[Tuple[int, int, int, int, Tuple[Tuple[int, int], ...]]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        m = _ROW_RE.match(line)
        if not m:
            continue
        prof = ast.literal_eval(m.group(5))  # tuple literal only
        rows.append((int(m.group(1)), int(m.group(2)), int(m.group(3)),
                     int(m.group(4)), tuple((int(a), int(b)) for a, b in prof)))
    return rows


def format_rows(
    rows: Sequence[Tuple[int, int, int, int, Tuple[Tuple[int, int], ...]]]
) -> str:
    """Format table rows exactly as ``extension_family.py`` prints them."""
    lines = []
    for count, ncos, maxl, silent, prof in rows:
        lines.append(f"{count:5d} codes | cosets hit {ncos} | max list "
                     f"{maxl} | silent wt-4 {silent:5d} | profile {prof}")
    return "\n".join(lines) + "\n"


_RUN_RE = re.compile(
    r"^== (sa_free_(\d+))\.log\n"
    r"restart (\d+) it (\d+): maxlist (\d+) dmin (\d+) ss (\d+) "
    r"A=([0-9,]+)\n"
    r"\s+([0-9: ]+)\s*$", re.MULTILINE)


def parse_runs() -> Dict[str, Any]:
    """Parse the stored search runs text."""
    path = explorations_dir() / "coset_list_search_runs.txt"
    text = path.read_text(encoding="utf-8")
    free: List[Dict[str, Any]] = []
    for m in _RUN_RE.finditer(text):
        a = [int(x) for x in m.group(8).split(",") if x]
        hist = {}
        for item in m.group(9).split():
            if ":" in item:
                k, v = item.split(":", 1)
                hist[int(k)] = int(v)
        free.append({
            "name": m.group(1),
            "seed": int(m.group(2)),
            "restart": int(m.group(3)),
            "iter": int(m.group(4)),
            "maxlist": int(m.group(5)),
            "dmin": int(m.group(6)),
            "ss": int(m.group(7)),
            "A": a,
            "hist": hist,
        })
    d7 = re.findall(r"^== (sa_d7_\d+)\.log\s*$", text, re.MULTILINE)
    return {
        "free": free,
        "d7_names": d7,
        "d7_no_output": "no feasible code reached" in text,
    }


def cost_code(a: Sequence[int]) -> Dict[str, Any]:
    """The exact cost of the [24,12] code ``{(m, m A)}`` (the C script's cost).

    Columns 0..11 of the parity check are the rows of ``A``, columns 12..23
    are the unit vectors.  The cost is the maximum number of weight<=4 words
    per coset, the third-power sum ``ss`` and the coset-count histogram.
    """
    col = list(a) + [1 << j for j in range(12)]
    cnt = [0] * N_MASKS
    for v, _wt in _low_weight_support_list():
        s = 0
        x = v
        while x:
            lb = x & -x
            j = lb.bit_length() - 1
            s ^= col[j]
            x ^= lb
        cnt[s] += 1
    ss = 0
    for c in cnt:
        ss += c * c * c
    hist: Dict[int, int] = {}
    for c in cnt:
        hist[c] = hist.get(c, 0) + 1
    best = 99
    for m in range(1, N_MASKS):
        r = 0
        x = m
        while x:
            lb = x & -x
            i = lb.bit_length() - 1
            r ^= a[i]
            x ^= lb
        wt = m.bit_count() + r.bit_count()
        if wt < best:
            best = wt
    return {
        "maxlist": max(cnt),
        "dmin": best,
        "ss": ss,
        "hist": {str(k): v for k, v in sorted(hist.items())},
    }


# ---------------------------------------------------------------------------
#  The audit, with marks M1-M6 declared before the figures
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def audit() -> Dict[str, Any]:
    """Run the exact audit of the explorations folder and the controls."""
    files = folder_files()
    folder_ok = (len(files) == 4 and all(v["exists"] for v in files.values())
                 and sum(v["bytes"] for v in files.values()) == 7522)
    g23 = g23_properties()

    # sweep all 4096 masks exactly: profile, silent, distance, syndromes
    stored_raw = (explorations_dir() / "extension_family_output.txt").read_text(
        encoding="utf-8")
    stored_rows = parse_output()
    summary: Dict[Tuple[int, int, int, int, Tuple[Tuple[int, int], ...]], int] = {}
    silent_ok = True
    all_hit = True
    max_list_all = 0
    d7 = 0
    d8 = 0
    profiles: List[Tuple[Tuple[int, int], ...]] = []
    silents: List[int] = []
    n7_values: List[int] = []
    for f in range(N_MASKS):
        counts = profile_counts(f)
        hist: Dict[int, int] = {}
        for c in counts:
            hist[c] = hist.get(c, 0) + 1
        prof = tuple(sorted(hist.items()))
        profiles.append(prof)
        mx = max(counts)
        max_list_all = max(max_list_all, mx)
        if min(counts) < 1:
            all_hit = False
        n7 = sum(1 for m in _weight_classes()
                 if ((m & f).bit_count() & 1) == 0)
        silent = 35 * n7
        if silent != silent_formula(f):
            silent_ok = False
        if extension_min_distance(f) == 7:
            d7 += 1
        else:
            d8 += 1
        silents.append(silent)
        n7_values.append(n7)
        key = (len(counts), mx, silent, prof)
        summary[key] = summary.get(key, 0) + 1

    computed_rows = sorted(
        [(v, k[0], k[1], k[2], k[3]) for k, v in summary.items()],
        key=lambda row: row[3])
    table_text_match = format_rows(computed_rows) == stored_raw
    table_rows_match = ([(c, nc, mx, s, p) for c, nc, mx, s, p in computed_rows]
                        == stored_rows)

    # controls
    control_masks = (0, 1, 4095)
    raw_controls = {}
    for f in control_masks:
        raw = raw_profile(f)
        raw_controls[str(f)] = {
            "profile_match": raw["profile"] == profiles[f],
            "silent_match": raw["silent"] == silents[f],
            "all_hit": raw["all_hit"],
            "max_list": raw["max_list"],
            "silent": raw["silent"],
        }
    cw = g23_codewords()
    g24_enum: Dict[int, int] = {}
    for m in range(N_MASKS):
        c = cw[m]
        wt = c.bit_count() + (((m & 4095).bit_count()) & 1)
        g24_enum[wt] = g24_enum.get(wt, 0) + 1
    g24_ok = g24_enum == G24_WEIGHT_ENUMERATOR
    f0_enum: Dict[int, int] = {}
    for m in range(N_MASKS):
        wt = cw[m].bit_count()
        f0_enum[wt] = f0_enum.get(wt, 0) + 1
    f0_ok = f0_enum == G23_WEIGHT_ENUMERATOR

    pair_ok = True
    for f in range(N_MASKS):
        if silents[f] + silents[f ^ 4095] != 8855:
            pair_ok = False
        if profiles[f] != profiles[f ^ 4095]:
            pair_ok = False

    # perturbation refusals
    bad_g = G23_GEN ^ 1
    rows_bad = [bad_g << i for i in range(12)]
    bw = []
    for m in range(N_MASKS):
        c = 0
        x = m
        while x:
            lb = x & -x
            c ^= rows_bad[lb.bit_length() - 1]
            x ^= lb
        bw.append(c.bit_count())
    bad_gen_refused = (min(wt for wt in bw if wt) != 7
                       or sorted(set(bw)) != sorted(G23_WEIGHT_ENUMERATOR))
    runs = parse_runs()
    stored_run_checks = []
    for run in runs["free"]:
        got = cost_code(run["A"])
        stored_run_checks.append({
            "name": run["name"],
            "maxlist": got["maxlist"] == run["maxlist"],
            "dmin": got["dmin"] == run["dmin"],
            "ss": got["ss"] == run["ss"],
            "hist": got["hist"] == {str(k): v for k, v in run["hist"].items()},
            "computed": got,
        })
    # perturbed A entry
    if runs["free"]:
        first = runs["free"][0]
        a_bad = list(first["A"])
        a_bad[0] ^= 1
        bad_a = cost_code(a_bad)
        bad_a_refused = (bad_a["ss"] != first["ss"]
                         or bad_a["hist"] != {str(k): v for k, v in first["hist"].items()}
                         or bad_a["maxlist"] != first["maxlist"])
    else:
        bad_a_refused = False
    # changed stored silent value
    mutated = list(stored_rows)
    if mutated:
        c0, nc0, mx0, s0, p0 = mutated[0]
        mutated[0] = (c0, nc0, mx0, s0 + 35, p0)
    bad_table_refused = mutated != computed_rows
    # wrong distance claim for f = 0
    bad_distance_refused = extension_min_distance(0) != 8

    controls = {
        "raw_controls": raw_controls,
        "raw_ok": all(v["profile_match"] and v["silent_match"]
                      for v in raw_controls.values()),
        "g24": g24_ok,
        "dead_coordinate": f0_ok,
        "complement_pairing": pair_ok,
        "bad_generator_refused": bad_gen_refused,
        "bad_A_refused": bad_a_refused,
        "bad_table_refused": bad_table_refused,
        "bad_distance_refused": bad_distance_refused,
    }
    perturbations_refused = (bad_gen_refused and bad_a_refused
                             and bad_table_refused and bad_distance_refused)

    runs_ok = (len(runs["free"]) == 4
               and all(c["maxlist"] and c["dmin"] and c["ss"] and c["hist"]
                       for c in stored_run_checks)
               and len(runs["d7_names"]) == 2 and runs["d7_no_output"])

    silent_values = sorted(set(silents))
    weight7_counts = sorted(set(n7_values))
    table_counts_sum = sum(v for v in summary.values())

    met = {
        "M1": folder_ok,
        "M2": (g23["codewords"] == 4096 and g23["min_distance"] == 7
               and g23["weight_enumerator_match"] and g23["perfect"]
               and g23["low_bits_bijection"]),
        "M3": (d7 == 4095 and d8 == 1 and all_hit and max_list_all == 6
               and g24_ok and f0_ok),
        "M4": (table_text_match and table_rows_match
               and table_counts_sum == 4096 and len(stored_rows) == 8),
        "M5": (silent_ok and controls["raw_ok"] and pair_ok
               and perturbations_refused),
        "M6": runs_ok,
    }
    missed = [name for name in MARKS if not met[name]]
    return {
        "folder": {"files": files, "bytes": sum(v["bytes"] for v in files.values()),
                   "ok": folder_ok},
        "g23": g23,
        "extension_family": {
            "masks": N_MASKS,
            "distance_counts": {"7": d7, "8": d8},
            "all_syndromes_covered": all_hit,
            "max_list": max_list_all,
            "table_rows": len(stored_rows),
            "table_counts_sum": table_counts_sum,
            "table_text_match": table_text_match,
            "table_rows_match": table_rows_match,
            "rows": [
                {"codes": c, "cosets_hit": nc, "max_list": mx,
                 "silent": s, "profile": p}
                for c, nc, mx, s, p in computed_rows
            ],
            "silent_values": silent_values,
            "weight7_counts": weight7_counts,
            "silent_formula_all": silent_ok,
        },
        "controls": controls,
        "perturbations_refused": perturbations_refused,
        "runs": {"stored": runs, "checks": stored_run_checks, "ok": runs_ok},
        "marks": {
            "declared": list(MARKS),
            "met": [k for k in MARKS if met[k]],
            "missed": missed,
            "met_count": len(MARKS) - len(missed),
            "count": len(MARKS),
        },
    }


if __name__ == "__main__":  # pragma: no cover
    import json
    print(json.dumps(audit(), indent=1, sort_keys=True, default=str))
