"""The other corpus readers read by tier (Phase 355).

``TIER_READERS_STUDY.md`` declares marks R1-R5.  It reads four corpus readers
on two slices of the corpus -- the whole corpus and the written slice (every
document whose tier is not ``supplied``) -- and on a small exact control
corpus declared in :mod:`glm_universal.knowledge.tier_readers_tasks`:

* ``similar`` (:func:`glm_universal.knowledge.answer.similar`): the top
  neighbours of each declared probe word from the positional sets;
* the word address (:func:`glm_universal.knowledge.word_address.address_book`
  and :func:`glm_universal.knowledge.word_address.nearest`): the window-scheme
  book, its words, its distinct addresses and the nearest lists;
* context sets (:func:`glm_universal.knowledge.model.context_sets`): the
  associated-context sets of each word;
* the respeller's vocabulary
  (:func:`glm_universal.runtime.respell.build_table`): the known words and
  the coordinates of the words with an address.

The readers are given the slice knowledge and nothing else; no reader module
is changed, and nothing here writes a stored measurement.  Exact and
float-free (D7).

*Created 18 December 2026 (Phase 355).*
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import integrity
from ..reasoning import exactness
from ..runtime import respell as rs
from . import answer as ans
from . import confidence_curve as ccv
from . import definition_grade as dg
from . import model as mdl
from . import reader as rd
from . import source_tiers as stt
from . import study as cks
from . import tier_readers_tasks as tasks
from . import word_address as wa

__all__ = ["MARKS", "tier_readers_report", "marks", "marks_report"]

#: Declared marks R1-R5.
MARKS = tasks.MARKS

_SOURCES = (
    "knowledge/tier_readers.py", "knowledge/tier_readers_tasks.py",
)

_STORED = {
    "study": cks,
    "source_tiers": stt,
    "confidence_curve": ccv,
    "definition_grade": dg,
}


# ---------------------------------------------------------------------------
#  The control corpus
# ---------------------------------------------------------------------------

def _control_documents() -> Tuple[Tuple[rd.Document, ...], Tuple[rd.Document, ...]]:
    """The control documents, written then supplied."""
    written: List[rd.Document] = []
    for pattern, word in tasks.WRITTEN_PREFIXES:
        body = (tasks.FILLER_SENTENCE + "\n\n"
                + tasks.WRITTEN_SENTENCE[word]).encode("utf-8")
        for i in range(tasks.WRITTEN_COUNT):
            doc = rd.read_bytes(pattern.format(i), body)
            assert doc is not None
            written.append(doc)
    supplied_body = (tasks.FILLER_SENTENCE + "\n\n"
                     + "\n\n".join(tasks.SUPPLIED_SENTENCES)).encode("utf-8")
    supplied: List[rd.Document] = []
    for i in range(tasks.SUPPLIED_COUNT):
        doc = rd.read_bytes(tasks.SUPPLIED_PREFIX.format(i), supplied_body)
        assert doc is not None
        supplied.append(doc)
    return tuple(written), tuple(supplied)


def _control_knowledge() -> Tuple[mdl.Knowledge, mdl.Knowledge]:
    """``(whole, written)`` knowledge of the control corpus, in memory."""
    written, supplied = _control_documents()
    whole = mdl.build(written + supplied, digest="control-tier-readers-whole")
    written_k = mdl.build(written, digest="control-tier-readers-written")
    return whole, written_k


# ---------------------------------------------------------------------------
#  Reading the slices
# ---------------------------------------------------------------------------

def _written_slice(knowledge: mdl.Knowledge) -> mdl.Knowledge:
    """The written slice: every document whose tier is not ``supplied``."""
    kept = tuple(d for d in knowledge.documents
                 if stt.tier_of(d.path) != "supplied")
    return mdl.build(kept, digest="written-slice:" + knowledge.digest)


def _similar_rows(probes: Sequence[str], whole: mdl.Knowledge,
                  written: mdl.Knowledge) -> Dict[str, Any]:
    rows: List[Dict[str, Any]] = []
    counts = {"same": 0, "changed": 0, "lost": 0, "gained": 0, "none": 0}
    for word in probes:
        w = ans.similar(word, whole)
        s = ans.similar(word, written)
        w_ok = bool(w.get("ok"))
        s_ok = bool(s.get("ok"))
        w_list = list(w.get("neighbours", ())) if w_ok else None
        s_list = list(s.get("neighbours", ())) if s_ok else None
        if w_ok and s_ok:
            kind = "same" if w_list == s_list else "changed"
        elif w_ok:
            kind = "lost"
        elif s_ok:
            kind = "gained"
        else:
            kind = "none"
        counts[kind] += 1
        rows.append({"word": word, "kind": kind,
                     "whole": w_list, "written": s_list,
                     "whole_refusal": None if w_ok else w.get("refusal"),
                     "written_refusal": None if s_ok else s.get("refusal")})
    return {"probes": len(probes), "counts": counts, "rows": rows}


def _nearest_list(word: str, addresses: Dict[str, Any],
                  index: Dict[Any, List[str]]) -> List[List[Any]]:
    return [[w, int(d)] for w, d in wa.nearest(word, addresses,
                                               index, k=ans.NEIGHBOURS)]


def _address_reading(probes: Sequence[str], whole: mdl.Knowledge,
                     written: mdl.Knowledge) -> Dict[str, Any]:
    whole_book = wa.address_book(whole, "window")
    written_book = wa.address_book(written, "window")
    whole_words = set(whole_book["words"])
    written_words = set(written_book["words"])
    shared = sorted(whole_words & written_words)
    same_address = sum(1 for w in shared
                       if whole_book["addresses"][w]
                       == written_book["addresses"][w])
    changed_address = len(shared) - same_address
    whole_idx = wa._index(whole_book["addresses"], whole.model.unigram)
    written_idx = wa._index(written_book["addresses"], written.model.unigram)
    rows: List[Dict[str, Any]] = []
    counts = {"same": 0, "changed": 0, "lost": 0, "gained": 0, "none": 0}
    for word in probes:
        w_has = word in whole_book["addresses"]
        s_has = word in written_book["addresses"]
        w_list = (_nearest_list(word, whole_book["addresses"], whole_idx)
                  if w_has else None)
        s_list = (_nearest_list(word, written_book["addresses"],
                                written_idx) if s_has else None)
        if w_list is not None and s_list is not None:
            kind = "same" if w_list == s_list else "changed"
        elif w_list is not None:
            kind = "lost"
        elif s_list is not None:
            kind = "gained"
        else:
            kind = "none"
        counts[kind] += 1
        rows.append({"word": word, "kind": kind,
                     "whole": w_list, "written": s_list})
    return {
        "whole_words": len(whole_words),
        "written_words": len(written_words),
        "shared_words": len(shared),
        "same_address": same_address,
        "changed_address": changed_address,
        "whole_only": sorted(whole_words - written_words),
        "written_only": sorted(written_words - whole_words),
        "distinct_vectors": {
            "whole": len(set(whole_book["vectors"].values())),
            "written": len(set(written_book["vectors"].values())),
        },
        "distinct_addresses": {
            "whole": len(set(whole_book["addresses"].values())),
            "written": len(set(written_book["addresses"].values())),
        },
        "probes": len(probes),
        "probe_counts": counts,
        "probe_rows": rows,
    }


def _context_reading(whole: mdl.Knowledge,
                     written: mdl.Knowledge) -> Dict[str, Any]:
    whole_sets = whole.contexts
    written_sets = written.contexts
    shared = sorted(set(whole_sets) & set(written_sets))
    same = grown = other = 0
    for w in shared:
        if whole_sets[w] == written_sets[w]:
            same += 1
        elif written_sets[w] < whole_sets[w]:
            grown += 1
        else:
            other += 1
    return {
        "whole_words": len(whole_sets),
        "written_words": len(written_sets),
        "shared_words": len(shared),
        "same_sets": same,
        "grown_sets": grown,
        "other_changed": other,
        "whole_only": sorted(set(whole_sets) - set(written_sets)),
        "written_only": sorted(set(written_sets) - set(whole_sets)),
    }


def _respell_reading_from_tables(whole_table: Dict[str, Any],
                                 written_table: Dict[str, Any]) -> Dict[str, Any]:
    whole_known = set(whole_table["known"])
    written_known = set(written_table["known"])
    whole_coords = whole_table["coordinates"]
    written_coords = written_table["coordinates"]
    shared_coords = sorted(set(whole_coords) & set(written_coords))
    same_coords = sum(1 for w in shared_coords
                      if whole_coords[w] == written_coords[w])
    return {
        "documents_read": {
            "whole": int(whole_table["documents_read"]),
            "written": int(written_table["documents_read"]),
        },
        "documents_left_out": {
            "whole": int(whole_table["documents_left_out"]),
            "written": int(written_table["documents_left_out"]),
        },
        "known": {"whole": len(whole_known), "written": len(written_known)},
        "lost": sorted(whole_known - written_known),
        "gained": sorted(written_known - whole_known),
        "coordinate_words": {"whole": len(whole_coords),
                             "written": len(written_coords)},
        "shared_coordinates": len(shared_coords),
        "same_coordinates": same_coords,
        "changed_coordinates": len(shared_coords) - same_coords,
        "written_only_coordinates": sorted(set(written_coords)
                                           - set(whole_coords)),
    }


def _respell_reading(whole: mdl.Knowledge,
                     written: mdl.Knowledge) -> Dict[str, Any]:
    return _respell_reading_from_tables(rs.build_table(whole),
                                        rs.build_table(written))


def _slice_report(probes: Sequence[str], whole: mdl.Knowledge,
                  written: mdl.Knowledge) -> Dict[str, Any]:
    similar = _similar_rows(probes, whole, written)
    address = _address_reading(probes, whole, written)
    contexts = _context_reading(whole, written)
    respell = _respell_reading(whole, written)
    return {"probes": list(probes), "similar": similar,
            "address": address, "contexts": contexts,
            "respell": respell}


# ---------------------------------------------------------------------------
#  The control reading
# ---------------------------------------------------------------------------

def _control_report() -> Dict[str, Any]:
    declared = tasks.CONTROL
    whole, written = _control_knowledge()
    written_docs, supplied_docs = _control_documents()
    tiers = {
        "written": sorted({stt.tier_of(d.path) for d in written_docs}),
        "supplied": sorted({stt.tier_of(d.path) for d in supplied_docs}),
    }
    slices = {
        "written_documents": len(written.documents),
        "whole_documents": len(whole.documents),
    }
    similar = {}
    for word, expected in declared["similar"].items():
        similar[word] = {
            "written": tuple(ans.similar(word, written)["neighbours"]),
            "whole": tuple(ans.similar(word, whole)["neighbours"]),
            "expected": expected,
        }
    contexts = _context_reading(whole, written)
    contexts["alpha"] = {
        "written": tuple(sorted(written.contexts["alpha"])),
        "whole": tuple(sorted(whole.contexts["alpha"])),
    }
    address = _address_reading(tasks.PROBE_WORDS[:2], whole, written)
    whole_table = rs.build_table(whole)
    written_table = rs.build_table(written)
    respell = _respell_reading_from_tables(whole_table, written_table)
    alpha_written = written_table["coordinates"].get("alpha")
    alpha_whole = whole_table["coordinates"].get("alpha")
    respell["alpha_coordinates_differ"] = alpha_written != alpha_whole
    respell["alpha_coordinates"] = {"written": alpha_written,
                                    "whole": alpha_whole}

    ok_slices = (
        slices["written_documents"] == declared["documents"]["written"]
        and slices["whole_documents"] == declared["documents"]["whole"]
        and len(supplied_docs) == declared["documents"]["supplied"]
        and "supplied" not in tiers["written"]
        and tiers["supplied"] == ["supplied"]
    )
    ok_similar = all(
        row["written"] == row["expected"]["written"]
        and row["whole"] == row["expected"]["whole"]
        and row["written"] != row["whole"]
        for row in similar.values())
    ok_contexts = (
        contexts["whole_words"] == declared["context_sets"]["words"]["whole"]
        and contexts["written_words"]
        == declared["context_sets"]["words"]["written"]
        and contexts["shared_words"] == declared["context_sets"]["shared"]
        and contexts["same_sets"] == declared["context_sets"]["same_sets"]
        and tuple(contexts["written_only"])
        == declared["context_sets"]["written_only"]
        and contexts["alpha"]["written"]
        == declared["context_sets"]["alpha"]["written"]
        and contexts["alpha"]["whole"] == declared["context_sets"]["alpha"]["whole"]
        and contexts["alpha"]["written"] != contexts["alpha"]["whole"]
    )
    ok_address = (
        address["whole_words"] == declared["address"]["book_words"]["whole"]
        and address["written_words"]
        == declared["address"]["book_words"]["written"]
        and tuple(address["written_only"])
        == declared["address"]["written_only"]
        and tuple(address["whole_only"]) == declared["address"]["whole_extra"]
        and address["distinct_vectors"] == declared["address"]["distinct_vectors"]
        and address["distinct_addresses"]
        == declared["address"]["distinct_addresses"]
        and address["changed_address"] == address["shared_words"]
        and all(
            tuple(tuple(p) for p in row["written"])
            == declared["address"]["nearest"][word]["written"]
            and tuple(tuple(p) for p in row["whole"])
            == declared["address"]["nearest"][word]["whole"]
            and row["kind"] == "changed"
            for word, row in zip(tasks.PROBE_WORDS[:2],
                                 address["probe_rows"])
        )
    )
    ok_respell = (
        respell["documents_read"] == declared["respell"]["documents_read"]
        and respell["documents_left_out"]
        == declared["respell"]["documents_left_out"]
        and respell["known"] == declared["respell"]["known"]
        and tuple(respell["lost"]) == declared["respell"]["lost"]
        and tuple(respell["gained"]) == declared["respell"]["gained"]
        and respell["coordinate_words"]
        == declared["respell"]["coordinate_words"]
        and respell["shared_coordinates"]
        == declared["respell"]["shared_coordinates"]
        and respell["same_coordinates"]
        == declared["respell"]["same_coordinates"]
        and respell["alpha_coordinates_differ"]
        == declared["respell"]["alpha_coordinates_differ"]
    )
    return {
        "slices": {**slices, "tiers": tiers},
        "similar": similar,
        "contexts": contexts,
        "address": address,
        "respell": respell,
        "checks": {
            "slices_ok": ok_slices,
            "similar_ok": ok_similar,
            "contexts_ok": ok_contexts,
            "address_ok": ok_address,
            "respell_ok": ok_respell,
        },
    }


# ---------------------------------------------------------------------------
#  The stored measurements and the report
# ---------------------------------------------------------------------------

def _stored_snapshot() -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for name, module in _STORED.items():
        path = Path(module.DATA_PATH)
        try:
            data = path.read_bytes()
        except OSError:
            data = None
        out[name] = (dict(module.state()), data)
    table = Path(rs.TABLE_PATH)
    try:
        table_bytes = table.read_bytes()
    except OSError:
        table_bytes = None
    out["respell_table"] = integrity.sha256_hex(table_bytes) if table_bytes else None
    return out


def tier_readers_report(knowledge: Optional[mdl.Knowledge] = None,
                        written: Optional[mdl.Knowledge] = None) -> Dict[str, Any]:
    """The controls and the readings of the four readers by tier.

    With no ``knowledge`` the live corpus is loaded once and the written
    slice is built from its documents.  When ``knowledge`` is given,
    ``written`` is the written slice of the same documents; if it is omitted
    the slice is built from ``knowledge``.
    """
    before = _stored_snapshot()
    control = _control_report()
    if knowledge is None:
        knowledge = mdl.load()
    if written is None:
        written = _written_slice(knowledge)
    probes = [w for w in tasks.PROBE_WORDS
              if w in knowledge.positions or w in written.positions]
    reading = _slice_report(probes, knowledge, written)
    reading["documents"] = {"whole": len(knowledge.documents),
                            "written": len(written.documents)}

    sim = reading["similar"]
    addr = reading["address"]
    ctx = reading["contexts"]
    rsp = reading["respell"]

    r1 = all(control["checks"].values())

    sim_counts = sim["counts"]
    r2 = (
        sim["probes"] > 0
        and sum(sim_counts.values()) == sim["probes"]
        and all(row["whole"] is not None and row["written"] is not None
                for row in sim["rows"])
    )

    addr_probe_counts = addr["probe_counts"]
    r3 = (
        addr["distinct_vectors"] == addr["distinct_addresses"]
        and addr["written_only"] == []
        and addr["same_address"] + addr["changed_address"]
        == addr["shared_words"]
        and addr["probes"] > 0
        and sum(addr_probe_counts.values()) == addr["probes"]
    )

    r4 = (
        ctx["written_only"] == []
        and ctx["same_sets"] + ctx["grown_sets"] + ctx["other_changed"]
        == ctx["shared_words"]
        and rsp["gained"] == []
        and rsp["written_only_coordinates"] == []
        and rsp["same_coordinates"] + rsp["changed_coordinates"]
        == rsp["shared_coordinates"]
    )

    after = _stored_snapshot()
    stored_unchanged = before == after
    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    r5 = stored_unchanged and sites == {} and certain == ()

    report: Dict[str, Any] = {
        "control": control,
        "reading": reading,
        "checks": {
            "control_ok": r1,
            "similar_ok": r2,
            "address_ok": r3,
            "context_respell_ok": r4,
            "stored_measurements_unchanged": stored_unchanged,
            "exact_path_ok": sites == {} and certain == (),
            "model_float_sites": sites,
            "certain_float_divisions": certain,
        },
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "R1": bool(c["control_ok"]),
        "R2": bool(c["similar_ok"]),
        "R3": bool(c["address_ok"]),
        "R4": bool(c["context_respell_ok"]),
        "R5": bool(c["stored_measurements_unchanged"] and c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
