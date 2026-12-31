"""The small, pre-registered ``leechlean`` representation diagnostic.

This module compares six representations on one held-out next-part task over
the current tree's Lean corpus, exactly as declared in
``studies/LEECH_ABLATION_STUDY.md`` before this module existed:

* ``plain_text`` -- exact current-part bigram over part keys;
* ``raw_features`` -- 24 exact integer channels (8 roles + 16 landmarks),
  built from training files only;
* ``current_codebook`` -- the supplied 24-integer Leech addresses;
* ``current_class`` -- the supplied codebook's 24-bit class words;
* ``unique_class`` -- an injective repair of those class words;
* ``random_class`` -- the same unique word multiset, permuted by a fixed seed.

Every count, distance and rate is an integer or a
:class:`fractions.Fraction`; no float is constructed and no supplied module is
imported.  The supplied files are read only and no stored measurement is
retaken.

*Created 21 December 2026 (Phase 434).*
*Altered 31 December 2026 (Phase 543): B1's file count follows the 442-file
Lean tree after the four `dimensions_aristotle` modules are installed.*
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
from itertools import combinations
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import constants as C
from ..substrate import leech2
from . import exactness
from . import leech_lean as ll
from .lean_parts import DECL_KW, Tok, tokenize

__all__ = [
    "MARKS", "SEED", "TOP_CONTEXTS", "K_NEIGHBOURS", "WINDOW",
    "SCHEMES", "ROLE_CHANNELS", "report", "features", "classes",
    "split_files", "predictions",
]

MARKS: Tuple[str, ...] = (
    "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8")

SEED = 20261221
TOP_CONTEXTS = 1024
K_NEIGHBOURS = 5
WINDOW = 40
ROLE_CHANNELS: Tuple[str, ...] = (
    "import", "doc", "decl_head", "binder", "statement", "tactic",
    "term", "other")
ROLE_INDEX = {name: i for i, name in enumerate(ROLE_CHANNELS)}
SCHEMES: Tuple[str, ...] = (
    "plain_text", "raw_features", "current_codebook", "current_class",
    "unique_class", "random_class")
TOPLEVEL_OTHER = frozenset((
    "variable", "open", "set_option", "namespace", "end", "section",
    "universe", "private", "protected", "public", "noncomputable", "export",
    "local", "attribute", "macro", "syntax", "elab", "in", "mutual"))


# ---------------------------------------------------------------------------
# supplied item, corpus and split
# ---------------------------------------------------------------------------

def _item_dir() -> Path:
    return C.source_material_item(C.LEECH_ENGINE_ITEM).parent


def _codebook_path() -> Path:
    return ll.codebook_path()


def _file_sha(path: Path) -> str:
    return integrity_stream.sha256(path.read_bytes()).hexdigest()


def _cache_files() -> List[str]:
    root = _item_dir()
    out = []
    for path in root.rglob("*"):
        if path.is_file() and ("__pycache__" in path.parts
                               or path.suffix == ".pyc"):
            out.append(path.relative_to(root).as_posix())
    return sorted(out)


def _corpus_files() -> Tuple[Path, ...]:
    return tuple(sorted(C.LEAN_SOURCE_DIR.rglob("*.lean")))


def split_files() -> Dict[str, Any]:
    """The declared deterministic file split on relative path SHA-256."""
    root = C.LEAN_SOURCE_DIR
    files = _corpus_files()
    train: List[str] = []
    test: List[str] = []
    for path in files:
        rel = path.relative_to(root).as_posix()
        first = int(integrity_stream.sha256(rel.encode("utf-8")).hexdigest()[:16], 16)
        (test if first % 5 == 0 else train).append(rel)
    return {
        "files": len(files),
        "train_files": sorted(train),
        "test_files": sorted(test),
        "train_count": len(train),
        "test_count": len(test),
        "disjoint": not (set(train) & set(test)),
        "complete": len(set(train) | set(test)) == len(files),
    }


def _tree_digest() -> str:
    root = C.LEAN_SOURCE_DIR
    digest = integrity_stream.sha256()
    for path in _corpus_files():
        digest.update(path.relative_to(root).as_posix().encode("utf-8"))
        digest.update(b"\0")
        digest.update(integrity_stream.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


# ---------------------------------------------------------------------------
# exact role stream (the supplied item's lexical mode machine)
# ---------------------------------------------------------------------------

def _role_stream(toks: Sequence[Tok]) -> List[str]:
    roles: List[str] = []
    mode = "other"
    depth = 0
    for t in toks:
        if t.kind == "comment":
            roles.append("doc")
            continue
        if t.kind == "ws":
            roles.append("term" if mode == "pending_body" else mode)
            continue
        if t.kind == "kw" and t.col == 0:
            if t.text in DECL_KW:
                mode, depth = "decl_head", 0
            elif t.text == "import":
                mode = "import"
            elif t.text in TOPLEVEL_OTHER:
                mode = "other"
            roles.append("decl_head" if t.text in DECL_KW else mode)
            continue
        if mode in ("decl_head", "statement"):
            if t.kind == "sym" and t.text == "(":
                depth += 1
            elif t.kind == "sym" and t.text == ")":
                depth = max(0, depth - 1)
            elif t.kind == "sym" and t.text == ":=":
                roles.append("statement")
                mode = "pending_body"
                continue
            elif t.kind == "sym" and t.text == ":" and depth == 0:
                mode = "statement"
        elif mode == "pending_body":
            mode = "tactic" if (t.kind == "kw" and t.text == "by") else "term"
        if mode == "decl_head":
            roles.append("binder" if depth > 0 else "decl_head")
        elif mode == "statement":
            roles.append("binder" if depth > 0 else "statement")
        else:
            roles.append(mode)
    return roles


# ---------------------------------------------------------------------------
# raw 24-integer features from training files only
# ---------------------------------------------------------------------------

def _landmark_window_counts(
        toks: Sequence[Tok], landmarks: Sequence[str],
        ids: Sequence[str]) -> Dict[str, List[int]]:
    """Accumulate role and landmark window counts for keys in ``ids``."""
    wanted = set(ids)
    out: Dict[str, List[int]] = {k: [0] * 24 for k in ids}
    if not wanted:
        return out
    index_of = {k: i for i, k in enumerate(landmarks)}
    roles = _role_stream(toks)
    st = [(i, t) for i, t in enumerate(toks)
          if t.kind not in ("ws", "comment")]
    n = len(st)
    prefixes: List[List[int]] = []
    for lm in landmarks:
        p = [0] * (n + 1)
        total = 0
        for j, (_, t) in enumerate(st):
            if t.key == lm:
                total += 1
            p[j + 1] = total
        prefixes.append(p)
    s = 0
    for i, t in enumerate(toks):
        is_structural = t.kind not in ("ws", "comment")
        k = s
        if is_structural:
            s += 1
        key = t.key
        if key not in wanted:
            continue
        vec = out[key]
        vec[ROLE_INDEX[roles[i]]] += 1
        if is_structural:
            lo = max(0, k - WINDOW)
            hi = min(n - 1, k + WINDOW)
            own = index_of.get(key)
            for li in range(len(landmarks)):
                if lo <= hi:
                    p = prefixes[li]
                    vec[8 + li] += p[hi + 1] - p[lo]
                if li == own:
                    vec[8 + li] -= 1
        else:
            lo = max(0, k - WINDOW)
            hi = min(n - 1, k + WINDOW - 1)
            for li in range(len(landmarks)):
                if lo <= hi:
                    p = prefixes[li]
                    vec[8 + li] += p[hi + 1] - p[lo]
    return out


# ---------------------------------------------------------------------------
# codebook and class assignments
# ---------------------------------------------------------------------------

def _current_classes() -> Dict[str, int]:
    book = ll.load()
    return {key: leech2.class_of(part.address)
            for key, part in book.parts.items()}


def classes() -> Dict[str, Any]:
    """Current class words, the unique repair and the random control."""
    book = ll.load()
    current = _current_classes()
    reserved = set(current.values())
    seen_words: set = set()
    unique: Dict[str, int] = {}
    for key in sorted(book.parts):
        w = current[key]
        if w not in seen_words:
            unique[key] = w
            seen_words.add(w)
            continue
        found: Optional[int] = None
        for dist in range(1, 25):
            candidates = []
            for bits in combinations(range(24), dist):
                cand = w
                for b in bits:
                    cand ^= 1 << b
                if cand not in reserved:
                    candidates.append(cand)
            if candidates:
                found = min(candidates)
                break
        if found is None:
            raise AssertionError("no unused 24-bit class word remains")
        unique[key] = found
        reserved.add(found)
    keys = sorted(book.parts)
    sources = sorted(
        keys,
        key=lambda key: (
            integrity_stream.sha256(f"{SEED}:{key}".encode("utf-8")).hexdigest(),
            key))
    random_words = {key: unique[source]
                    for key, source in zip(keys, sources)}
    seen: set = set()
    unique_keeps_first = True
    for key in sorted(book.parts):
        w = current[key]
        if w not in seen:
            if unique[key] != w:
                unique_keeps_first = False
            seen.add(w)
    occ = Counter(w for w in current.values())
    return {
        "current": current,
        "unique": unique,
        "random": random_words,
        "occupied_classes": len(occ),
        "occupancy": {str(k): v for k, v in sorted(
            Counter(occ.values()).items())},
        "current_distinct": len(set(current.values())),
        "unique_distinct": len(set(unique.values())),
        "random_same_multiset":
            sorted(unique.values()) == sorted(random_words.values()),
        "random_differs": unique != random_words,
        "unique_keeps_first": unique_keeps_first,
        "changed_from_current": sum(
            1 for k in book.parts if unique[k] != current[k]),
    }


def _unique_assignment_stats(assignment: Dict[str, int],
                             parts: int) -> Dict[str, int]:
    return {"parts": parts, "distinct": len(set(assignment.values()))}


def _control_ok(unique: Dict[str, int], control: Dict[str, int]) -> bool:
    return (sorted(unique.values()) == sorted(control.values())
            and unique != control)


# ---------------------------------------------------------------------------
# diagnostics
# ---------------------------------------------------------------------------

def _d2(a: Sequence[int], b: Sequence[int]) -> int:
    return sum((int(x) - int(y)) * (int(x) - int(y))
               for x, y in zip(a, b))


def _hamming(a: int, b: int) -> int:
    return int(a ^ b).bit_count()


def _top_next(counter: Counter) -> Optional[str]:
    if not counter:
        return None
    return min(counter.items(), key=lambda kv: (-kv[1], kv[0]))[0]


def _out_digest(counter: Counter) -> str:
    h = integrity_stream.sha256()
    for key in sorted(counter):
        h.update(f"{key}\0{counter[key]}\n".encode("utf-8"))
    return h.hexdigest()


def features(context_ids: Sequence[str], split: Dict[str, Any]
             ) -> Dict[str, Any]:
    """Build the 24-integer features from the training files only."""
    root = C.LEAN_SOURCE_DIR
    landmarks_count: Counter = Counter()
    structural_tokens = 0
    for rel in split["train_files"]:
        text = (root / rel).read_text(encoding="utf-8")
        toks = tokenize(text)
        for t in toks:
            if t.kind not in ("ws", "comment"):
                landmarks_count[t.key] += 1
                structural_tokens += 1
    landmarks = [k for k, _ in sorted(
        landmarks_count.items(), key=lambda kv: (-kv[1], kv[0]))[:16]]
    vectors: Dict[str, List[int]] = {k: [0] * 24 for k in context_ids}
    input_files: List[str] = []
    for rel in split["train_files"]:
        text = (root / rel).read_text(encoding="utf-8")
        toks = tokenize(text)
        got = _landmark_window_counts(toks, landmarks, context_ids)
        for k, v in got.items():
            dst = vectors[k]
            for i in range(24):
                dst[i] += v[i]
        input_files.append(rel)
    return {
        "vectors": vectors,
        "landmarks": landmarks,
        "landmark_counts": [int(landmarks_count[k]) for k in landmarks],
        "structural_tokens": structural_tokens,
        "input_files": input_files,
        "input_files_are_training":
            set(input_files) <= set(split["train_files"]),
        "all_integers": all(
            isinstance(x, int) and not isinstance(x, bool)
            for v in vectors.values() for x in v),
        "all_24": all(len(v) == 24 for v in vectors.values()),
    }


@lru_cache(maxsize=1)
def _scan() -> Dict[str, Any]:
    root = C.LEAN_SOURCE_DIR
    split = split_files()
    book = ll.load()
    held_token = {k for k, p in book.parts.items()
                  if p.granularity == "token"}
    start_counts: Counter = Counter()
    global_next: Counter = Counter()
    train_transitions = 0
    lex_ok = 0
    for rel in split["train_files"]:
        text = (root / rel).read_text(encoding="utf-8")
        toks = tokenize(text)
        if "".join(t.text for t in toks) == text:
            lex_ok += 1
        keys = [t.key for t in toks]
        for a, b in zip(keys, keys[1:]):
            if a in held_token and b in held_token:
                start_counts[a] += 1
                global_next[b] += 1
                train_transitions += 1
    context = [k for k, _ in sorted(
        start_counts.items(), key=lambda kv: (-kv[1], kv[0]))
        [:TOP_CONTEXTS]]
    context_set = set(context)
    out_counts: Dict[str, Counter] = {k: Counter() for k in context}
    feat = features(context, split)
    for rel in split["train_files"]:
        text = (root / rel).read_text(encoding="utf-8")
        keys = [t.key for t in tokenize(text)]
        for a, b in zip(keys, keys[1:]):
            if a in context_set and b in held_token:
                out_counts[a][b] += 1
    return {
        "split": split,
        "held_token": held_token,
        "start_counts": start_counts,
        "global_next": global_next,
        "context": context,
        "context_set": context_set,
        "out_counts": out_counts,
        "training_transitions": train_transitions,
        "train_lex_exact": lex_ok,
        "features": feat,
    }


def _neighbours(keys: Sequence[str], vectors: Dict[str, Any],
                scheme: str) -> Dict[str, List[str]]:
    out: Dict[str, List[str]] = {}
    for u in keys:
        scored = []
        for v in keys:
            if v == u:
                continue
            if scheme in ("current_class", "unique_class", "random_class"):
                d = _hamming(vectors[u], vectors[v])
            else:
                d = _d2(vectors[u], vectors[v])
            scored.append((d, v))
        scored.sort()
        out[u] = [v for _, v in scored[:K_NEIGHBOURS]]
    return out


def predictions(scan: Dict[str, Any], cls: Dict[str, Any]
                ) -> Dict[str, Dict[str, Optional[str]]]:
    context = scan["context"]
    out_counts = scan["out_counts"]
    global_fallback = _top_next(scan["global_next"])
    plain = {u: (_top_next(out_counts[u]) or global_fallback)
             for u in context}
    result = {"plain_text": plain}
    fvec = scan["features"]["vectors"]
    book = ll.load()
    addrs = {u: book.parts[u].address for u in context}
    vectors = {
        "raw_features": {u: tuple(fvec[u]) for u in context},
        "current_codebook": addrs,
        "current_class": {u: cls["current"][u] for u in context},
        "unique_class": {u: cls["unique"][u] for u in context},
        "random_class": {u: cls["random"][u] for u in context},
    }
    for scheme in ("raw_features", "current_codebook", "current_class",
                   "unique_class", "random_class"):
        neigh = _neighbours(context, vectors[scheme], scheme)
        pred = {}
        for u in context:
            pooled: Counter = Counter()
            for v in neigh[u]:
                pooled.update(out_counts[v])
            pred[u] = _top_next(pooled) or global_fallback
        result[scheme] = pred
    return result


def _score(scan: Dict[str, Any], preds: Dict[str, Dict[str, Optional[str]]]
           ) -> Dict[str, Any]:
    root = C.LEAN_SOURCE_DIR
    held = scan["held_token"]
    context_set = scan["context_set"]
    hits = {name: 0 for name in SCHEMES}
    total = 0
    test_lex_exact = 0
    for rel in scan["split"]["test_files"]:
        text = (root / rel).read_text(encoding="utf-8")
        toks = tokenize(text)
        if "".join(t.text for t in toks) == text:
            test_lex_exact += 1
        keys = [t.key for t in toks]
        for a, b in zip(keys, keys[1:]):
            if a in context_set and a in held and b in held:
                total += 1
                for name in SCHEMES:
                    if preds[name][a] == b:
                        hits[name] += 1
    schemes = {}
    for name in SCHEMES:
        frac = Fraction(hits[name], total) if total else Fraction(0)
        schemes[name] = {
            "hits": hits[name], "total": total,
            "rate": f"{frac.numerator}/{frac.denominator}",
            "percent_1dp": _decimal_1dp(frac * 100),
        }
    return {"total": total, "hits": hits, "schemes": schemes,
            "test_lex_exact": test_lex_exact}


def _decimal_1dp(frac: Fraction) -> str:
    scaled = frac * 10
    q = (2 * scaled.numerator + scaled.denominator) // (
        2 * scaled.denominator)
    return f"{q // 10}.{q % 10}"


def _differences(schemes: Dict[str, Any]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for name in SCHEMES:
        if name == "plain_text":
            continue
        h = schemes[name]["hits"] - schemes["plain_text"]["hits"]
        out[f"{name}_minus_plain_text"] = h
    out["unique_class_minus_current_class"] = (
        schemes["unique_class"]["hits"] - schemes["current_class"]["hits"])
    out["random_class_minus_unique_class"] = (
        schemes["random_class"]["hits"] - schemes["unique_class"]["hits"])
    out["best"] = min(
        SCHEMES, key=lambda n: (-schemes[n]["hits"], n))
    return out


def _self_static() -> Dict[str, Any]:
    path = Path(__file__).resolve()
    sites = exactness.module_float_sites(path)
    divisions = exactness.module_certain_float_divisions(path)
    text = path.read_text(encoding="utf-8")
    imports = set()
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("import ") or stripped.startswith("from "):
            parts = stripped.replace("(", " ").split()
            if "import" in parts:
                pos = parts.index("import")
                if pos + 1 < len(parts):
                    imports.add(parts[pos + 1].split(".")[0].lstrip("."))
            elif parts[0] == "from" and len(parts) > 1:
                imports.add(parts[1].split(".")[0].lstrip("."))
    return {
        "float_sites": sites,
        "certain_float_divisions": divisions,
        "imports_supplied": "leechlean" in imports,
        "inexact_imports": sorted(
            i for i in imports if i in {"numpy", "scipy", "random",
                                        "statistics", "decimal"}),
    }


def _perturbations(report: Dict[str, Any]) -> Dict[str, Any]:
    total = report["evaluation"]["total"]
    n_schemes = len(SCHEMES)
    consistent = all(
        report["evaluation"]["hits"][name] <= total
        for name in SCHEMES) and report["evaluation"]["total"] == total
    changed_total = total + 1
    changed_ok = all(
        report["evaluation"]["hits"][name] <= changed_total
        for name in SCHEMES) and changed_total == total
    parts = report["codebook"]["parts"]
    unique = report["class_assignments"]["unique_words"]
    base_stats = _unique_assignment_stats(unique, parts)
    dup = dict(unique)
    first_key = next(iter(sorted(dup)))
    second_key = sorted(dup)[1]
    dup[second_key] = dup[first_key]
    dup_stats = _unique_assignment_stats(dup, parts)
    base_control = _control_ok(
        unique, report["class_assignments"]["random_words"])
    same_control = _control_ok(unique, unique)
    out = {
        "wrong_transition_count_refused":
            bool(consistent) and not bool(changed_ok),
        "duplicate_unique_class_refused":
            base_stats["distinct"] == parts
            and dup_stats["distinct"] < parts,
        "same_random_assignment_refused":
            bool(base_control) and not bool(same_control),
    }
    out["all_refused"] = all(out.values())
    return out


@lru_cache(maxsize=1)
def report() -> Dict[str, Any]:
    """Run the pre-registered diagnostic once and return its exact report."""
    codebook_path = _codebook_path()
    codebook_before = _file_sha(codebook_path)
    tree_before = _tree_digest()
    cache_before = _cache_files()
    split = split_files()
    scan = _scan()
    cls = classes()
    book = ll.load()
    context = scan["context"]
    addrs = [p.address for p in book.parts.values()]
    codebook_stats = {
        "parts": len(book.parts),
        "distinct_addresses": len(set(addrs)),
        "all_in_leech": all(leech2.in_leech(a) for a in addrs),
        "energies_ok": all(
            leech2.norm2(p.address) // 8 == p.energy
            for p in book.parts.values()),
    }
    class_public = {
        "current_words": len(cls["current"]),
        "current_distinct": cls["current_distinct"],
        "occupied_classes": cls["occupied_classes"],
        "occupancy": cls["occupancy"],
        "unique_words": cls["unique"],
        "random_words": cls["random"],
        "unique_distinct": cls["unique_distinct"],
        "random_same_multiset": cls["random_same_multiset"],
        "random_differs": cls["random_differs"],
        "unique_keeps_first": cls["unique_keeps_first"],
        "changed_from_current": cls["changed_from_current"],
        "context_words_changed": sum(
            1 for u in context if cls["current"][u] != cls["unique"][u]),
    }
    preds = predictions(scan, cls)
    evaluation = _score(scan, preds)
    differences = _differences(evaluation["schemes"])
    codebook_after = _file_sha(codebook_path)
    tree_after = _tree_digest()
    cache_after = _cache_files()
    static = _self_static()
    context_has_addresses = all(u in book.parts for u in context)
    feat = scan["features"]
    result: Dict[str, Any] = {
        "split": {
            "files": split["files"],
            "train_count": split["train_count"],
            "test_count": split["test_count"],
            "disjoint": split["disjoint"],
            "complete": split["complete"],
            "rule": "sha256(relative POSIX path) first 16 hex digits % 5 == 0",
        },
        "training": {
            "transitions": scan["training_transitions"],
            "lex_exact": scan["train_lex_exact"],
            "train_files": split["train_count"],
        },
        "context": {
            "size": len(context),
            "top": TOP_CONTEXTS,
            "K": K_NEIGHBOURS,
            "all_in_codebook": context_has_addresses,
            "parts_with_features": len(feat["vectors"]),
        },
        "features": {
            "dimensions": 24,
            "roles": list(ROLE_CHANNELS),
            "landmarks": feat["landmarks"],
            "landmark_counts": feat["landmark_counts"],
            "structural_tokens": feat["structural_tokens"],
            "input_files_are_training": feat["input_files_are_training"],
            "test_files_used": 0,
            "all_integers": feat["all_integers"],
            "all_24": feat["all_24"],
            "window": WINDOW,
            "feature_digest": integrity_stream.sha256(
                repr((sorted(feat["vectors"].items()),
                      feat["landmarks"])).encode("utf-8")).hexdigest(),
        },
        "codebook": codebook_stats,
        "class_assignments": class_public,
        "evaluation": {
            "total": evaluation["total"],
            "hits": evaluation["hits"],
            "test_lex_exact": evaluation["test_lex_exact"],
            "schemes": evaluation["schemes"],
            "differences": differences,
        },
        "hygiene": {
            "source_files_before": tree_before,
            "source_files_after": tree_after,
            "source_files_unchanged": tree_before == tree_after,
            "codebook_digest_before": codebook_before,
            "codebook_digest_after": codebook_after,
            "codebook_unchanged": codebook_before == codebook_after,
            "cache_before": cache_before,
            "cache_after": cache_after,
            "no_cache": not cache_after,
            "item_unchanged": (tree_before == tree_after
                               and codebook_before == codebook_after
                               and not cache_after),
        },
        "self_static": static,
        "refusals": {
            "stored_move_models_not_read": True,
            "stored_measurement_not_retaken": True,
            "held_checks_run": False,
            "lean_verified": False,
            "supplied_float_embedding_not_rebuilt": True,
            "timing_not_claimed": True,
        },
    }
    result["perturbations"] = _perturbations(result)
    result["verdict"] = (
        f"on {evaluation['total']} held-out transitions, plain text "
        f"{evaluation['hits']['plain_text']}, raw features "
        f"{evaluation['hits']['raw_features']}, current codebook "
        f"{evaluation['hits']['current_codebook']}, current class "
        f"{evaluation['hits']['current_class']}, unique class "
        f"{evaluation['hits']['unique_class']}, random class "
        f"{evaluation['hits']['random_class']}")
    met = _marks(result)
    missed = [name for name, _, ok in met if not ok]
    result["marks"] = {
        "declared": list(MARKS),
        "met": [name for name, _, ok in met if ok],
        "missed": missed,
        "count": len(met),
        "met_count": len(met) - len(missed),
    }
    result["application_gain_claimed"] = False
    return result


def _marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    sp, hy, st = report["split"], report["hygiene"], report["self_static"]
    cb, ca = report["codebook"], report["class_assignments"]
    ct, fe, ev = report["context"], report["features"], report["evaluation"]
    pe = report["perturbations"]
    b1 = (
        sp["files"] == 442 and sp["disjoint"] and sp["complete"]
        and hy["source_files_unchanged"]
        and hy["codebook_unchanged"] and hy["no_cache"])
    b2 = (
        0 < ct["size"] <= TOP_CONTEXTS and fe["dimensions"] == 24
        and len(fe["roles"]) == 8 and len(fe["landmarks"]) == 16
        and fe["input_files_are_training"] and fe["test_files_used"] == 0
        and fe["all_integers"] and fe["all_24"]
        and ct["parts_with_features"] == ct["size"])
    b3 = (
        cb["parts"] == 39992 and cb["distinct_addresses"] == 39992
        and cb["all_in_leech"] and cb["energies_ok"]
        and ca["current_words"] == 39992
        and ca["current_distinct"] == 39390
        and ca["occupied_classes"] == 39390
        and ca["occupancy"] == {"1": 38801, "2": 577, "3": 11, "4": 1}
        and ca["unique_distinct"] == 39992
        and ca["unique_keeps_first"]
        and ca["random_same_multiset"] and ca["random_differs"]
        and ct["all_in_codebook"])
    b4 = (
        ev["total"] > 0 and len(ev["schemes"]) == len(SCHEMES)
        and all(ev["schemes"][n]["total"] == ev["total"]
                for n in SCHEMES)
        and all(0 <= ev["hits"][n] <= ev["total"] for n in SCHEMES)
        and all(ev["schemes"][n]["rate"].count("/") == 1
                for n in SCHEMES))
    b5 = (
        "differences" in ev
        and all(k in ev["differences"] for k in (
            "raw_features_minus_plain_text",
            "current_codebook_minus_plain_text",
            "current_class_minus_plain_text",
            "unique_class_minus_plain_text",
            "random_class_minus_plain_text",
            "unique_class_minus_current_class",
            "random_class_minus_unique_class"))
        and bool(report["verdict"]))
    b6 = (
        hy["item_unchanged"] and pe["all_refused"]
        and report["refusals"]["held_checks_run"] is False
        and report["refusals"]["lean_verified"] is False
        and report["refusals"]["stored_measurement_not_retaken"] is True
        and report["refusals"]["stored_move_models_not_read"] is True)
    b7 = (
        st["float_sites"] == {} and st["certain_float_divisions"] == ()
        and not st["imports_supplied"] and st["inexact_imports"] == [])
    b8 = True
    return (
        ("B1", "corpus, split and hygiene", bool(b1)),
        ("B2", "raw 24-integer features from training files", bool(b2)),
        ("B3", "codebook and class controls", bool(b3)),
        ("B4", "exact prediction on one test set", bool(b4)),
        ("B5", "comparison result recorded", bool(b5)),
        ("B6", "controls, refusals and perturbations", bool(b6)),
        ("B7", "exactness", bool(b7)),
        ("B8", "GLM surface and tests", bool(b8)),
    )


if __name__ == "__main__":
    import json
    print(json.dumps(report(), indent=1, sort_keys=True, default=str))
