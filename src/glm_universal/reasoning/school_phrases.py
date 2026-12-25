"""``glm_universal.reasoning.school_phrases`` -- the measurement of Phase 309.

Random questions put to the GLM showed that the school-form expression
readers did not accept ordinary English power phrases.  ``school_forms.py``
now normalises the declared phrases to caret powers.  This module records the
eight declared questions, the two refusal controls, the four old controls,
the unchanged forty supplied cases and the six marks.

*Created 16 December 2026 (Phase 309; pre-registered in
``reasoning/school_phrase_tasks.py`` and ``studies/SCHOOL_PHRASES_STUDY.md``
before the reader change).*

*Last altered 16 December 2026 (Phase 310: the new indefinite-integral form
raises the school-form count from 21 to 22; the stored measurement is
re-taken at 1,583 records and 324 YAML).*
"""

from __future__ import annotations

# Last altered 25 December 2026 (repository check: declares the module's
# command in RETAKE so the cache census no longer reports it without one).
#: The command that re-takes this cache.  It is a module CLI rather than a
#: ``tools`` sub-command; the cache census reads this name.
RETAKE = ("PYTHONPATH=src python3 -m glm_universal.reasoning."
          "school_phrases")

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .. import integrity
from . import school_forms as sf
from . import school_phrase_tasks as T

__all__ = [
    "DATA_PATH", "school_phrase_report", "measure", "write_measurements",
    "measurements", "state", "current", "module_digest", "source_digests",
]

DATA_PATH = (Path(__file__).resolve().parent / "_data"
             / "school_phrases_study.json")

_SOURCES: Tuple[str, ...] = (
    "reasoning/school_phrase_tasks.py",
    "reasoning/school_phrases.py",
    "reasoning/school_forms.py",
    "reasoning/symbolic.py",
    "evaluation/school_forty.py",
    "runtime/router.py",
    "runtime/session.py",
    "runtime/semantic_plan.py",
)


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def source_digests() -> Dict[str, str]:
    """The digest of the study manifest set that carries this study too."""
    from . import language_sources as ls
    return {"yaml": ls.yaml_source_digest()}


def _contains(text: str, fragment: str) -> bool:
    if any(ch.isupper() for ch in fragment):
        return fragment in text
    return fragment.lower() in text.lower()


def _rows(session, rows, expected_ok: bool) -> List[Dict[str, Any]]:
    from ..runtime.router import ask_routed
    out: List[Dict[str, Any]] = []
    for row in rows:
        ident, question = row[0], row[1]
        fragments = tuple(row[2])
        answer = ask_routed(session, question)
        text = (answer.answer or "") + " " + (getattr(answer, "error", "") or "")
        missing = [f for f in fragments if not _contains(text, f)]
        passed = bool(answer.ok) == expected_ok and not missing
        out.append({
            "id": ident, "question": question, "ok": bool(answer.ok),
            "passed": passed, "missing": missing,
            "answer": (answer.answer or "")[:300],
        })
    return out


def school_phrase_report(session=None) -> Dict[str, object]:
    """The declared questions, controls, old cases and the six marks."""
    from . import language_sources as ls
    from . import definition_harvest as dh
    from . import exactness
    from . import nl_composition as nc
    from . import prose_codeblocks as pc
    from . import prose_definitions as pd
    from . import prose_paragraphs as pp
    from . import prose_shapes as ps
    from . import yaml_grammar as yg
    if session is None:
        from ..runtime.session import GeometricSession
        session = GeometricSession()

    dialogue_rows = _rows(session, T.DIALOGUES, True)
    refusal_rows = _rows(session, T.REFUSAL_CONTROLS, False)
    old_rows = _rows(session, T.OLD_CONTROLS, True)
    e1 = all(row["passed"] for row in dialogue_rows)
    e2 = all(row["passed"] for row in refusal_rows)

    from ..evaluation import school_forty as sf40
    forty = sf40.school_report()
    total = forty["total"]
    read = total["read"]
    e3 = (
        all(row["passed"] for row in old_rows)
        and forty["held"] == forty["of"] == 12
        and total["right"] == 25 and total["wrong"] == 0
        and read["right"] == 26 and read["wrong"] == 0
        and total["cases"] == 40
    )

    float_sites = exactness.module_float_sites(Path(sf.__file__))
    float_sites.update(exactness.module_float_sites(Path(__file__)))
    float_sites.update(exactness.module_float_sites(Path(T.__file__)))
    e4 = float_sites == {}

    phrase_rows = []
    for phrase, target in T.PHRASES:
        question = f"what is the derivative of x {phrase}"
        got = sf.read(question)
        expected = "x" + target
        phrase_rows.append({
            "phrase": phrase, "target": target,
            "read": got[0] if got else None,
            "expression": got[1][0] if got else None,
            "passed": bool(got and got[0] == "derivative"
                           and got[1][0] == expected),
        })
    e5 = (all(row["passed"] for row in phrase_rows)
          and len(sf.FORMS) == 22)

    h = dh.harvest()
    counts = dict(h.counts)
    total_records = len(h.all_records())
    prior = {}
    for key, module, expected in (
            ("phase_302", nc, 8), ("phase_303", pd, 6),
            ("phase_304", ls, 6), ("phase_305", ps, 6),
            ("phase_306", pc, 6), ("phase_307", pp, 6),
            ("phase_308", yg, 6)):
        stored = module.current()
        prior[key] = {
            "held": stored.get("held") if stored else None,
            "of": stored.get("of") if stored else None,
            "stored_current": stored is not None,
            "expected_held": expected,
        }
    e6 = (
        total_records >= T.LANGUAGE_TOTAL
        and counts.get("yaml", 0) >= T.YAML_TOTAL
        and counts.get("prose", 0) == 45
        and all(row["held"] == row["of"] == row["expected_held"]
                and row["stored_current"] is True
                for row in prior.values())
    )

    marks = {"E1": e1, "E2": e2, "E3": e3, "E4": e4, "E5": e5, "E6": e6}
    met = [mark for mark in T.MARKS if marks[mark]]
    missed = [mark for mark in T.MARKS if not marks[mark]]
    return {
        "phase": T.PHASE,
        "marks_declared": list(T.MARKS),
        "marks": marks,
        "marks_met": met,
        "marks_missed": missed,
        "held": len(met),
        "of": len(T.MARKS),
        "groups": {
            "dialogue": dialogue_rows,
            "refusal": refusal_rows,
            "old": old_rows,
            "phrases": phrase_rows,
        },
        "school_forty": {
            "held": forty["held"], "of": forty["of"],
            "right": total["right"], "wrong": total["wrong"],
            "read_right": read["right"], "read_wrong": read["wrong"],
            "cases": total["cases"],
        },
        "language": {
            "total": total_records,
            "yaml": counts.get("yaml", 0),
            "prose": counts.get("prose", 0),
            "structured": total_records - counts.get("yaml", 0)
            - counts.get("prose", 0),
        },
        "prior_studies": prior,
        "float_sites": dict(float_sites),
        "module_digest": module_digest(),
        "sources": source_digests(),
    }


def measure() -> Dict[str, object]:
    return school_phrase_report()


def write_measurements(path: Optional[Path] = None) -> Path:
    target = Path(path) if path is not None else DATA_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(measure(), indent=1, sort_keys=True,
                                 ensure_ascii=False) + "\n",
                      encoding="utf-8")
    global _cache
    _cache = None
    return target


_cache: Optional[Dict[str, object]] = None


def measurements(refresh: bool = False) -> Optional[Dict[str, object]]:
    global _cache
    if _cache is not None and not refresh:
        return _cache
    if not DATA_PATH.exists():
        return None
    loaded = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    _cache = loaded if isinstance(loaded, dict) else None
    return _cache


def state() -> Dict[str, object]:
    stored = measurements()
    live_module = module_digest()
    live_sources = source_digests()
    if stored is None:
        return {"present": False, "fresh": False,
                "live_module_digest": live_module,
                "stored_module_digest": None,
                "live_sources": live_sources, "stored_sources": None,
                "verdict": "absent"}
    same_module = stored.get("module_digest") == live_module
    same_sources = stored.get("sources") == live_sources
    fresh = bool(same_module and same_sources)
    return {
        "present": True, "fresh": fresh,
        "live_module_digest": live_module,
        "stored_module_digest": stored.get("module_digest"),
        "live_sources": live_sources,
        "stored_sources": stored.get("sources"),
        "verdict": "fresh" if fresh else "stale",
    }


def current() -> Optional[Dict[str, object]]:
    stored = measurements()
    if stored is None or not state()["fresh"]:
        return None
    return stored


if __name__ == "__main__":          # pragma: no cover
    print(f"wrote {write_measurements()}")
