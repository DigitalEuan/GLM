"""The data-file rule of ``define`` (Phase 353).

``DEFINE_DATA_RANK_STUDY.md`` declares marks D1-D5.  A stored measurement
(JSON or CSV) is a report of an earlier answer, not a definition source, so
:mod:`glm_universal.knowledge.answer` skips candidates whose source label is
in ``NON_DEFINITION_SOURCES``; ``source_of`` keeps the ``data file`` label for
the other readings.  Three small exact controls in
:mod:`glm_universal.knowledge.define_data_rank_tasks` read the marks; the
stored measurements are never retaken or written here.  Exact and float-free
(D7).

*Created 18 December 2026 (Phase 353).*
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Tuple

from ..reasoning import exactness
from . import answer as ans
from . import confidence_curve as ccv
from . import define_data_rank_tasks as tasks
from . import definition_grade as dg
from . import model as mdl
from . import reader as rd
from . import source_tiers as stt
from . import study as cks

__all__ = ["MARKS", "data_rank_report", "marks", "marks_report"]

#: Declared marks D1-D5.
MARKS = tasks.MARKS

_SOURCES = (
    "knowledge/answer.py", "knowledge/define_data_rank.py",
    "knowledge/define_data_rank_tasks.py", "knowledge/source_tiers.py",
)

_STORED = {
    "study": cks,
    "source_tiers": stt,
    "confidence_curve": ccv,
    "definition_grade": dg,
}


def _documents() -> Tuple[rd.Document, rd.Document]:
    """The two control documents: written Markdown and a JSON measurement."""
    written = rd.read_bytes(
        tasks.WRITTEN_PATH,
        "\n\n".join(tasks.WRITTEN_PARAGRAPHS).encode("utf-8"))
    data = rd.read_bytes(
        tasks.DATA_PATH,
        json.dumps(tasks.DATA_STRINGS, indent=1).encode("utf-8"))
    assert written is not None and data is not None
    return written, data


def _knowledge() -> mdl.Knowledge:
    """The synthetic control corpus, built in memory."""
    return mdl.build(_documents(), digest="synthetic-define-data-rank")


def _defining(term: str, knowledge: mdl.Knowledge
              ) -> List[Tuple[rd.Sentence, Tuple[int, str]]]:
    """Every raw sentence that defines ``term``, before any source skip."""
    toks = ans.tokens_of(term)
    out: List[Tuple[rd.Sentence, Tuple[int, str]]] = []
    for sid in ans.mention_ids(toks, knowledge):
        sentence = knowledge.sentences[sid]
        if ans.match_pattern(sentence, toks) is not None:
            out.append((sentence, ans.source_of(sentence)))
    return out


def _data_candidates(term: str, knowledge: mdl.Knowledge) -> List[str]:
    return [s.address for s, (_, label) in _defining(term, knowledge)
            if label == "data file"]


def _support(term: str, sentence: rd.Sentence, knowledge: mdl.Knowledge) -> int:
    ctx = ans.context(term, knowledge, "sentence")
    words = list(ctx.get("words", ())) if ctx.get("ok") else []
    return ans.support(sentence.tokens, words, ans.tokens_of(term))


def _stored_snapshot(module: Any) -> Tuple[Dict[str, Any], Any]:
    """The stored measurement's state and bytes (``None`` when absent)."""
    path = Path(module.DATA_PATH)
    try:
        data = path.read_bytes()
    except OSError:
        data = None
    return dict(module.state()), data


def _read_answer(got: Dict[str, Any]) -> Dict[str, Any]:
    keys = ("ok", "address", "source", "support", "text", "refusal")
    return {key: got.get(key) for key in keys if key in got}


def data_rank_report() -> Dict[str, Any]:
    """The live small controls and marks D1-D5."""
    before = {name: _stored_snapshot(module)
              for name, module in _STORED.items()}
    knowledge = _knowledge()
    written_doc, data_doc = _documents()
    source_of_data = ans.source_of(data_doc.sentences[0])
    source_of_written = ans.source_of(written_doc.sentences[0])

    terms = (tasks.EXCLUDED["term"], tasks.DATA_FILE_ONLY["term"],
             tasks.OLD_KEPT["term"])
    answers: Dict[Tuple[str, str], Dict[str, Any]] = {}
    no_data_answer = True
    for term in terms:
        for ranking in ("context", "pattern"):
            got = ans.define(term, knowledge, ranking=ranking)
            answers[(term, ranking)] = got
            if got.get("ok") and any(row.get("source") == "data file"
                                     for row in got.get("answers", [])):
                no_data_answer = False
    d1 = (
        "data file" in ans.SOURCES
        and ans.NON_DEFINITION_SOURCES == ("data file",)
        and source_of_data == (5, "data file")
        and source_of_written == (1, "state document")
        and no_data_answer
    )

    ex = tasks.EXCLUDED
    ex_raw = _defining(ex["term"], knowledge)
    ex_data = _data_candidates(ex["term"], knowledge)
    ex_ctx = answers[(ex["term"], "context")]
    ex_pat = answers[(ex["term"], "pattern")]
    ex_support = {
        label: _support(ex["term"], sentence, knowledge)
        for sentence, (_, label) in ex_raw
    }
    ex_after_addresses = [r["address"] for r in ex_ctx.get("answers", [])]
    d2 = (
        ex["old_address"] in ex_data
        and ex["old_address"] not in ex_after_addresses
        and ex_support.get("data file") == ex["old_support"]
        and ex_support.get("state document") == ex["new_support"]
        and ex_ctx.get("ok") is True
        and ex_ctx.get("address") == ex["new_address"]
        and ex_ctx.get("source") == ex["new_source"]
        and ex_ctx.get("support") == ex["new_support"]
        and ex_ctx.get("text") == ex["new_text"]
        and len(ex_after_addresses) == 1
        and ex_pat.get("ok") is True
        and ex_pat.get("address") == ex["new_address"]
    )

    only = tasks.DATA_FILE_ONLY
    only_data = _data_candidates(only["term"], knowledge)
    only_ctx = answers[(only["term"], "context")]
    only_pat = answers[(only["term"], "pattern")]
    d3 = (
        only["old_address"] in only_data
        and only_ctx.get("ok") is False
        and only["refusal_has"] in only_ctx.get("refusal", "")
        and only_pat.get("ok") is False
        and only["refusal_has"] in only_pat.get("refusal", "")
    )

    kept = tasks.OLD_KEPT
    kept_data = _data_candidates(kept["term"], knowledge)
    kept_ctx = answers[(kept["term"], "context")]
    kept_pat = answers[(kept["term"], "pattern")]
    d4 = (
        kept["data_address"] in kept_data
        and kept_ctx.get("ok") is True
        and kept_ctx.get("address") == kept["address"]
        and kept_ctx.get("source") == kept["source"]
        and kept_ctx.get("text") == kept["text"]
        and kept_pat.get("ok") is True
        and kept_pat.get("address") == kept["address"]
    )

    after = {name: _stored_snapshot(module)
             for name, module in _STORED.items()}
    stored_unchanged = (
        all(before[name][0] == after[name][0] for name in before)
        and all(before[name][1] == after[name][1] for name in before)
    )
    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    d5 = stored_unchanged and sites == {} and certain == ()

    report: Dict[str, Any] = {
        "controls": {
            "excluded": {
                "term": ex["term"], "data_candidates": ex_data,
                "support": ex_support,
                "context": _read_answer(ex_ctx),
                "pattern": _read_answer(ex_pat),
            },
            "data_file_only": {
                "term": only["term"], "data_candidates": only_data,
                "context": _read_answer(only_ctx),
                "pattern": _read_answer(only_pat),
            },
            "old_kept": {
                "term": kept["term"], "data_candidates": kept_data,
                "context": _read_answer(kept_ctx),
                "pattern": _read_answer(kept_pat),
            },
        },
        "checks": {
            "data_file_excluded_ok": d1,
            "higher_support_data_file_excluded_ok": d2,
            "data_file_only_refuses_ok": d3,
            "old_answer_kept_ok": d4,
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
        "D1": bool(c["data_file_excluded_ok"]),
        "D2": bool(c["higher_support_data_file_excluded_ok"]),
        "D3": bool(c["data_file_only_refuses_ok"]),
        "D4": bool(c["old_answer_kept_ok"]),
        "D5": bool(c["stored_measurements_unchanged"] and c["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
