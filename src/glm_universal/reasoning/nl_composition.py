"""``glm_universal.reasoning.nl_composition`` -- wider natural-language
composition over harvested meanings, with clear refusals.

*Created 15 December 2026 (Phase 302; pre-registered in
``studies/NL_COMPOSITION_STUDY.md`` and ``reasoning/nl_composition_tasks.py``
before this code or its measurement).*

*Last altered 28 December 2026 (T4: a reading prefilter skips the definition
harvest when no parser shape can match the text; the stored measurement is
re-taken with this round's study manifest).*

*Last altered 17 December 2026 (Phase 319: the YAML tags census module and its
declared tasks join the digest sources; the stored measurement is re-taken
with this round's study manifest).*

*Last altered 17 December 2026 (Phase 316: the module digest also covers the
YAML anchors-and-aliases reader and its declared tasks; the stored measurement
is re-taken with the new slice records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 304: YAML study and witness records join
the harvest and render through the same meaning path; the source digest covers
the language modules too).*

*Last altered 16 December 2026 (Phase 308: the module digest also covers the
general YAML reader and its declared tasks; the stored measurement is
re-taken with the new scalar-path records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 307: the module digest also covers the
later-paragraph reader and its declared tasks; the stored measurement is
re-taken with the new prose records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 306: the module digest also covers the
code-block reader and its declared tasks; the stored measurement is re-taken
with the new prose records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 305: the module digest also covers the
prose-shape reader and its declared tasks; the stored measurement is re-taken
with the new prose records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 303: prose definition records join the
harvest and render through the same meaning path; the source digest covers the
prose modules too).*

*Last altered 16 December 2026 (review: the source digest covers the register,
rule and router modules too; a class-mismatch refusal no longer repeats its
marker; the stored writer writes once).*

The reader composes the harvested meanings of
:mod:`glm_universal.reasoning.definition_harvest`.  It answers only when every
part of the answer is read or derived from a harvested meaning, and otherwise
returns a named refusal with the missing class, condition, term, relation or
unit named.  It never guesses and never turns a bare word list into meaning:
judge words such as ``hot`` are read only with their comparison class, and an
unqualified ``is X hot?`` refuses with the missing comparison class named.

Exact and float-free (D7).  The measurement is declared in
:mod:`glm_universal.reasoning.nl_composition_tasks`.
"""

from __future__ import annotations

# Last altered 25 December 2026 (repository check: declares the module's
# command in RETAKE so the cache census no longer reports it without one).
#: The command that re-takes this cache.  It is a module CLI rather than a
#: ``tools`` sub-command; the cache census reads this name.
RETAKE = ("PYTHONPATH=src python3 -m glm_universal.reasoning."
          "nl_composition")

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from .. import integrity
from ..data_objects import comparison_classes as cc
from . import definition_harvest as dh
from . import measure_view as mvw
from . import nl_composition_tasks as T

__all__ = [
    "Refusal", "parse", "reads", "ask", "answer", "measure",
    "write_measurements", "nl_composition_report", "module_digest",
    "measurements", "state", "current",
]


class Refusal(ValueError):
    """A named refusal: what was missing is part of the message."""

    def __init__(self, marker: str, message: str) -> None:
        super().__init__(message)
        self.marker = marker
        self.message = message

    def __str__(self) -> str:
        return f"{self.marker}: {self.message}"


def _clean(text: str) -> str:
    t = (text or "").strip().lower().replace("what’s", "what is")
    t = t.replace("what's", "what is")
    t = re.sub(r"[?!.]+$", "", t).strip()
    return " ".join(t.split())


def _strip_article(words: str) -> str:
    w = " ".join(words.split()).strip()
    for lead in ("the ", "a ", "an "):
        if w.startswith(lead):
            return w[len(lead):].strip()
    return w


def _strip_subject(words: str) -> str:
    w = _clean(words)
    for lead in ("the element ", "the quantity ", "the molecule ",
                 "the unit ", "the word ", "the term ", "the law ",
                 "the "):
        if w.startswith(lead):
            return w[len(lead):].strip()
    return w


def _relation_name(phrase: str) -> str:
    phrase = " ".join(phrase.lower().split())
    mapping = {
        "related to": "related_to", "is related to": "related_to",
        "relates to": "related_to",
        "converted to": "converts_to", "converts to": "converts_to",
        "convert to": "converts_to", "is converted to": "converts_to",
        "causes": "causes", "cause": "causes",
        "drives": "drives", "drive": "drives",
        "opposes": "opposes", "oppose": "opposes",
        "a derivative of": "derivative_of",
        "derivative of": "derivative_of",
        "is a derivative of": "derivative_of",
        "is derivative of": "derivative_of",
        "a form of": "form_of", "form of": "form_of",
        "is a form of": "form_of",
        "measured in": "measured_in", "is measured in": "measured_in",
    }
    if phrase in mapping:
        return mapping[phrase]
    if phrase.startswith("is "):
        phrase = phrase[3:].strip()
    return phrase.replace(" ", "_")


def _is_judge(h: dh.Harvest, word: str) -> Optional[dh.Meaning]:
    for record in h.records_for(word):
        if record.kind == "measure" and record.context_required:
            return record
    return None


def _subject_term(h: dh.Harvest, body: str) -> Optional[Tuple[str, str]]:
    """The longest harvested term that starts ``body``, and the remainder."""
    body = body.strip()
    candidates: List[str] = sorted(
        list(h.records) + [a for a, t in h.aliases.items() if t],
        key=lambda x: (-len(x), x))
    for candidate in candidates:
        if body == candidate or body.startswith(candidate + " "):
            target = candidate if candidate in h.records else h.aliases[candidate]
            return target, body[len(candidate):].strip()
    return None


@dataclass(frozen=True)
class Parsed:
    """One parsed question: its action and grounded arguments."""

    action: str
    args: Tuple[str, ...] = ()
    note: str = ""


def _parse_meaning(t: str, h: dh.Harvest) -> Optional[Parsed]:
    # Operation definition: law / formula.
    for pattern, group in (
        (r"what is the (.+?) law", 1),
        (r"what is the law of (.+)", 1),
        (r"what is the (.+?) formula", 1),
        (r"what is the formula for (.+)", 1),
        (r"what is the formula of (.+)", 1),
    ):
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        term = h.term_of(_strip_article(m.group(group)))
        if term is None:
            continue
        if not any(r.kind in ("law", "form") for r in h.records_for(term)):
            continue
        return Parsed("meaning", (term,), "operation")
    for pattern in (
        r"what is the meaning of (.+)",
        r"what does (.+?) mean",
        r"define (.+)",
    ):
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        term = h.term_of(_strip_article(m.group(1)))
        if term is not None:
            return Parsed("meaning", (term,), "definition")
    m = re.fullmatch(r"(?:what is|what are|tell me about|explain) (.+)", t)
    if m:
        term = h.term_of(_strip_subject(m.group(1)))
        if term is not None:
            return Parsed("meaning", (term,), "definition")
    return None


def _parse_context(t: str, h: dh.Harvest) -> Optional[Parsed]:
    patterns = (
        r"what is (.+?) in (.+)",
        r"what is (.+?) for (.+)",
        r"what does (.+?) mean (?:in|for) (.+)",
    )
    for pattern in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        word = _strip_article(m.group(1))
        term = h.term_of(word)
        if term is None or _is_judge(h, term) is None:
            continue
        klass = _strip_article(m.group(2))
        if not klass or " " in klass and len(klass.split()) > 3:
            continue
        return Parsed("context", (term, _clean(klass)), "relative measure")
    return None


def _parse_quantity_expr(rest: str, h: dh.Harvest
                         ) -> Tuple[Optional[str], Tuple[str, ...]]:
    """Resolve a direct term or a relation phrase to one target term.

    Raises :class:`Refusal` when the term, relation or target cannot be
    grounded, naming the missing item.
    """
    text = _clean(rest)
    text = _strip_article(text)
    path: List[str] = []
    body: Optional[str] = None
    if text.startswith("quantity "):
        body = text[len("quantity "):].strip()
        if body.startswith("that "):
            body = body[len("that "):].strip()
    if body is not None:
        found = _subject_term(h, body)
        if found is None:
            raise Refusal("no harvested definition",
                          f"no harvested definition for '{text}'")
        subject, remainder = found
        if not remainder:
            return subject, ()
        predicate = _relation_name(remainder)
        objects: List[str] = []
        for record in h.records_for(subject):
            for p, o in record.relations:
                if p == predicate:
                    objects.append(dh.normalise_term(o))
        objects = list(dict.fromkeys(objects))
        if not objects:
            raise Refusal(
                "underivable",
                f"the harvested meaning of {subject} holds no relation "
                f"'{predicate}', so the quantity in '{text}' cannot be "
                f"derived")
        if len(objects) > 1:
            raise Refusal(
                "underivable",
                f"{subject} {predicate} has {len(objects)} values "
                f"({', '.join(objects)}); one quantity cannot be derived")
        target = objects[0]
        path.append(f"{subject} {predicate} {target}")
        return target, tuple(path)
    term = h.term_of(text)
    if term is None:
        raise Refusal("no harvested definition",
                      f"no harvested definition for '{text}'")
    return term, ()


def _unit_of(h: dh.Harvest, term: str) -> Tuple[str, str, List[str]]:
    """``(relation object or register unit, symbol, source notes)``."""
    measured: List[str] = []
    symbols: List[str] = []
    sources: List[str] = []
    for record in h.records_for(term):
        for p, o in record.relations:
            if p == "measured_in":
                measured.append(str(o))
        if record.kind == "quantity" and record.unit:
            symbols.append(record.unit)
        if record.kind in ("quantity", "concept"):
            sources.append(record.source)
    measured = list(dict.fromkeys(measured))
    symbols = list(dict.fromkeys(symbols))
    if measured:
        value = measured[0]
        if len(measured) > 1:
            raise Refusal("underivable",
                          f"{term} measured_in has {len(measured)} values "
                          f"({', '.join(measured)}); one unit cannot be "
                          f"derived")
        symbol = symbols[0] if symbols else ""
        if symbol and symbol.lower() == value.lower():
            symbol = ""
        return value, symbol, sources
    if symbols:
        return symbols[0], symbols[0], sources
    raise Refusal(
        "underivable",
        f"{term} has no harvested measured_in relation or unit, so its unit "
        f"cannot be derived")


def _dimension_of(h: dh.Harvest, term: str) -> Tuple[str, List[str]]:
    dims: List[str] = []
    sources: List[str] = []
    for record in h.records_for(term):
        if record.dimension:
            dims.append(record.dimension)
            sources.append(record.source)
    dims = list(dict.fromkeys(dims))
    if not dims:
        raise Refusal("underivable",
                      f"{term} has no harvested dimension, so its dimension "
                      f"cannot be derived")
    if len(dims) > 1:
        raise Refusal("underivable",
                      f"{term} has {len(dims)} different dimensions "
                      f"({', '.join(dims)}); one dimension cannot be derived")
    return dims[0], sources


def _parse_property(t: str, h: dh.Harvest) -> Optional[Parsed]:
    unit_patterns = (
        r"what is (.+?) measured in",
        r"what unit is (.+?) measured in",
        r"in what unit is (.+?) measured",
        r"which unit measures (.+)",
        r"what is the (?:si )?unit of (.+)",
    )
    for pattern in unit_patterns:
        m = re.fullmatch(pattern, t)
        if m:
            return Parsed("unit", (m.group(1),), "unit")
    dim_patterns = (
        r"what are the dimensions of (.+)",
        r"what is the dimensions? of (.+)",
        r"what dimensions? does (.+?) have",
    )
    for pattern in dim_patterns:
        m = re.fullmatch(pattern, t)
        if m:
            return Parsed("dimension", (m.group(1),), "dimension")
    return None


def _parse_relation(t: str, h: dh.Harvest) -> Optional[Parsed]:
    patterns = (
        (r"what is (.+?) related to", "related_to"),
        (r"what is (.+?) converted to", "converts_to"),
        (r"what is (.+?) converts to", "converts_to"),
        (r"what does (.+?) convert to", "converts_to"),
        (r"what does (.+?) cause", "causes"),
        (r"what does (.+?) drive", "drives"),
        (r"what does (.+?) oppose", "opposes"),
        (r"(.+?) converts to what", "converts_to"),
        (r"(.+?) causes what", "causes"),
        (r"what is (.+?) the derivative of", "derivative_of"),
        (r"what is (.+?) a derivative of", "derivative_of"),
        (r"what is (.+?) a form of", "form_of"),
        (r"what is (.+?) the inverse of", "inverse_of"),
        (r"what is (.+?) the form of", "form_of"),
    )
    for pattern, predicate in patterns:
        m = re.fullmatch(pattern, t)
        if not m:
            continue
        term = h.term_of(_strip_article(m.group(1)))
        if term is not None:
            return Parsed("relation", (term, predicate), "relation")
    return None


def _parse_vague(t: str, h: dh.Harvest) -> Optional[Parsed]:
    m = re.fullmatch(r"is (.+?) ([a-z_]+)", t)
    if not m:
        return None
    subject, word = m.group(1).strip(), m.group(2)
    term = h.term_of(word)
    if term is None:
        return None
    if _is_judge(h, term) is None:
        return None
    return Parsed("vague", (term, subject), "judge word without context")


def _may_read(t: str) -> bool:
    """Whether any parser shape can match ``t``; skips the harvest when not."""
    if t.startswith(("what ", "define ", "tell me about ", "explain ",
                      "in what unit is ", "which unit measures ", "is ")):
        return True
    return t.endswith((" converts to what", " causes what"))


def parse(text: str, harvested: Optional[dh.Harvest] = None) -> Optional[Parsed]:
    """Read ``text`` as a definition/composition question, or ``None``.

    Only the shapes this round owns are read; every other text returns
    ``None`` so the existing machine reads it as before.
    """
    t = _clean(text)
    if not t or not _may_read(t):
        return None
    h = harvested if harvested is not None else dh.harvest()
    for parser in (_parse_vague, _parse_context, _parse_property,
                   _parse_relation):
        got = parser(t, h)
        if got is not None:
            return got
    got = _parse_meaning(t, h)
    if got is not None:
        return got
    return None


def reads(text: str) -> bool:
    """Whether this round reads ``text``."""
    return parse(text) is not None


def _solution(text: str, kind: str, answer: str, ok: bool,
              expected: Optional[Mapping[str, str]] = None,
              payload: Optional[Mapping[str, object]] = None,
              error: Optional[str] = None):
    from ..runtime.parser import Query
    from ..runtime.solution import Solution
    query = Query(raw=text, normalised=_clean(text), kind="task",
                  rule="nl_composition", trace=("definition harvest",))
    return Solution(query=query, kind=kind, answer=answer,
                    expected=dict(expected or {}),
                    payload=dict(payload or {}), ok=ok, error=error)


def _refused(text: str, refusal: Refusal, payload: Optional[Mapping[str, object]] = None):
    message = str(refusal)
    return _solution(text, "definition", f"refused: {message}", False,
                     payload=payload, error=message)


def _refusal_payload(action: str, args: Tuple[str, ...]) -> Dict[str, object]:
    return {"harvested": True, "action": action,
            "arguments": list(args)}


def _context_answer(term: str, klass: str, h: dh.Harvest):
    try:
        reading = mvw.read(term, klass)
    except mvw.MeasureBoundary as boundary:
        try:
            cls = cc.class_by_name(klass)
            q = cls.quantity
        except (KeyError, ValueError):
            q = ""
        judge = _is_judge(h, term)
        quantity = judge.facet("quantity") if judge else ""
        if q and quantity and q != quantity:
            raise Refusal(
                "class mismatch",
                f"'{term}' measures {quantity} and comparison class '{klass}' "
                f"is {q}; a comparison class of the wrong quantity cannot be "
                f"read")
        raise Refusal(
            "meaning incomplete",
            f"no comparison class '{klass}' for '{term}'; "
            f"{boundary}") from None
    # Format exact magnitudes in the context classes.
    readings = []
    for record in h.records_for(term):
        if record.kind == "measure":
            for key, value in record.facets:
                if key.startswith("reading:"):
                    readings.append((key[len("reading:"):], value))
    examples = []
    for name in ("tea", "stellar_surface"):
        for label, value in readings:
            if label == name:
                examples.append(f"{name} = {value}")
    example = "; ".join(examples)
    bracket = f"[{dh.format_factor(reading.low)}, {dh.format_factor(reading.high)}]"
    answer = (
        f"{term} in {klass} is {dh.format_magnitude(reading.magnitude, reading.unit)} "
        f"at position {reading.position} of the {reading.quantity} bracket "
        f"{bracket} {reading.unit}; measured_in {reading.quantity}; path: "
        f"{term} measures {reading.quantity}, read in comparison class "
        f"{klass}")
    if example:
        answer += f"; context examples: {example}"
    return _solution(
        f"what is {term} in {klass}", "definition", answer, True,
        expected={"value": dh.format_magnitude(reading.magnitude, reading.unit),
                  "quantity": reading.quantity, "class": klass},
        payload={"harvested": True, "action": "context", "term": term,
                 "class": klass, "position": str(reading.position),
                 "low": str(reading.low), "high": str(reading.high),
                 "magnitude": str(reading.magnitude), "unit": reading.unit})


def _vague_refusal(term: str, subject: str, h: dh.Harvest):
    judge = _is_judge(h, term)
    assert judge is not None
    classes = [key[len("reading:"):] for key, _v in judge.facets
               if key.startswith("reading:")]
    examples = {key[len("reading:"):]: value for key, value in judge.facets
                if key.startswith("reading:")}
    example = ""
    if "tea" in examples and "stellar_surface" in examples:
        example = (f"; the same word is {examples['tea']} in tea and "
                   f"{examples['stellar_surface']} on stellar_surface")
    quantity = judge.facet("quantity")
    raise Refusal(
        "meaning incomplete",
        f"'{term}' is a judge word on the {quantity} scale and needs a "
        f"comparison class (context) to decide whether {subject} is {term}; "
        f"available classes: {', '.join(classes)}{example}; without a "
        f"comparison class the answer cannot be derived")


def answer(text: str, harvested: Optional[dh.Harvest] = None):
    """Answer one parsed question, or return ``None`` when not owned."""
    if not _may_read(_clean(text)):
        return None
    h = harvested if harvested is not None else dh.harvest()
    parsed = parse(text, h)
    if parsed is None:
        return None
    action, args = parsed.action, parsed.args
    try:
        if action == "vague":
            term, subject = args
            _vague_refusal(term, subject, h)
        if action == "context":
            return _context_answer(args[0], args[1], h)
        if action == "meaning":
            term = args[0]
            rendered = dh.render_meaning(h, term)
            if rendered is None:
                raise Refusal("no harvested definition",
                              f"no harvested definition for '{term}'")
            return _solution(
                text, "definition", rendered, True,
                expected={"term": term, "plan": "definition"},
                payload={"harvested": True, "action": "meaning",
                         "term": term,
                         "sources": [r.source for r in h.records_for(term)]})
        if action == "relation":
            term, predicate = args
            objects: List[str] = []
            sources: List[str] = []
            for record in h.records_for(term):
                for p, o in record.relations:
                    if p == predicate:
                        objects.append(dh.normalise_term(o))
                        sources.append(record.source)
            objects = list(dict.fromkeys(objects))
            if not objects:
                raise Refusal(
                    "underivable",
                    f"the harvested meaning of {term} holds no relation "
                    f"'{predicate}', so the relation cannot be derived")
            if len(objects) > 1:
                raise Refusal(
                    "underivable",
                    f"{term} {predicate} has {len(objects)} values "
                    f"({', '.join(objects)}); one relation cannot be derived")
            obj = objects[0]
            msg = (f"{term} {predicate} {obj}: {term} "
                   f"{predicate.replace('_', ' ')} {obj}")
            if sources:
                msg += f" [harvested relation: {', '.join(dict.fromkeys(sources))}]"
            return _solution(
                text, "composition", msg, True,
                expected={"value": obj, "relation": predicate,
                          "plan": "relation"},
                payload={"harvested": True, "action": "relation",
                         "term": term, "relation": predicate, "value": obj,
                         "sources": list(dict.fromkeys(sources))})
        if action == "unit":
            target, path = _parse_quantity_expr(args[0], h)
            assert target is not None
            value, symbol, sources = _unit_of(h, target)
            msg = f"{target} is measured in {value}"
            if symbol:
                msg += f" (unit symbol {symbol})"
            msg += f"; measured_in {value}"
            if path:
                msg += "; path: " + " -> ".join(path) + \
                    f" -> {target} measured_in {value}"
            if sources:
                msg += f" [harvested: {', '.join(sources)}]"
            return _solution(
                text, "composition", msg, True,
                expected={"value": value, "unit_symbol": symbol,
                          "plan": "unit", "path": " -> ".join(path)},
                payload={"harvested": True, "action": "unit",
                         "target": target, "value": value, "symbol": symbol,
                         "path": list(path), "sources": sources})
        if action == "dimension":
            target, path = _parse_quantity_expr(args[0], h)
            assert target is not None
            dim, sources = _dimension_of(h, target)
            msg = f"{target} has dimension {dim}"
            if path:
                msg += "; path: " + " -> ".join(path) + \
                    f" -> dimension of {target} = {dim}"
            if sources:
                msg += f" [harvested: {', '.join(sources)}]"
            return _solution(
                text, "composition", msg, True,
                expected={"value": dim, "plan": "dimension",
                          "path": " -> ".join(path)},
                payload={"harvested": True, "action": "dimension",
                         "target": target, "value": dim,
                         "path": list(path), "sources": sources})
    except Refusal as refusal:
        return _refused(text, refusal, _refusal_payload(action, args))
    raise AssertionError(f"unhandled action {action!r}")  # pragma: no cover


def ask(session, text: str):
    """The runtime entry: answer ``text``, or return ``None`` if not owned."""
    del session                    # the harvest and composition are pure data
    return answer(text)


# ===========================================================================
# MEASUREMENT -- the declared benchmark and marks
# ===========================================================================

DATA_PATH = Path(__file__).resolve().parent / "_data" / "nl_composition_study.json"

_SOURCES: Tuple[str, ...] = (
    "reasoning/nl_composition.py",
    "reasoning/nl_composition_tasks.py",
    "reasoning/definition_harvest.py",
    "reasoning/prose_definitions.py",
    "reasoning/prose_definition_tasks.py",
    "reasoning/language_sources.py",
    "reasoning/language_tasks.py",
    "reasoning/prose_shapes.py",
    "reasoning/prose_shape_tasks.py",
    "reasoning/prose_codeblocks.py",
    "reasoning/prose_code_tasks.py",
    "reasoning/prose_paragraphs.py",
    "reasoning/prose_paragraph_tasks.py",
    "reasoning/yaml_grammar.py",
    "reasoning/yaml_grammar_tasks.py",
    "reasoning/yaml_aliases.py",
    "reasoning/yaml_alias_tasks.py",
    "reasoning/yaml_tags.py",
    "reasoning/yaml_tag_tasks.py",
    "reasoning/yaml_nodes.py",
    "reasoning/yaml_node_tasks.py",
    "knowledge/reader.py",
    "knowledge/answer.py",
    "reasoning/measure_view.py",
    "reasoning/escalation.py",
    "reasoning/derive_rule.py",
    "reasoning/school_forms.py",
    "reasoning/science_facts.py",
    "reasoning/physics_laws.py",
    "data_objects/comparison_classes.py",
    "data_objects/semantic_lexicon.py",
    "data_objects/physics.py",
    "data_objects/elements.py",
    "data_objects/molecules.py",
    "data_objects/mathematics.py",
    "data_objects/harmonics.py",
    "runtime/semantic_plan.py",
    "runtime/router.py",
)


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def _has(text: str, fragment: str) -> bool:
    if any(ch.isupper() for ch in fragment):
        return fragment in text
    return fragment.lower() in text.lower()


def _contains_all(text: str, fragments: Sequence[str]) -> Tuple[bool, List[str]]:
    missing = [f for f in fragments if not _has(text, f)]
    return not missing, missing


def _run_group(session, rows, expected_ok: bool, marker_index: int = -1):
    out = []
    for row in rows:
        rid, question = row[0], row[1]
        if expected_ok:
            marker = ""
            fragments = (row[2],) if isinstance(row[2], str) else tuple(row[2])
        else:
            marker = row[2]
            fragments = tuple(row[3])
        from ..runtime import router
        routed = router.route(session, question)
        text = routed.text or ""
        if expected_ok:
            passed = bool(routed.answered) and _contains_all(text, fragments)[0]
            missing = _contains_all(text, fragments)[1]
            reason = ""
        else:
            ok_frag, missing = _contains_all(text, fragments)
            reason_ok = marker.lower() in text.lower()
            passed = (not routed.answered) and ok_frag and reason_ok
            if routed.answered:
                reason = "answered"
            elif not reason_ok:
                reason = f"missing reason marker {marker!r}"
            elif missing:
                reason = "missing fragments"
            else:
                reason = ""
        out.append({"id": rid, "question": question, "answered": bool(routed.answered),
                    "passed": passed, "missing": missing,
                    "failure": reason, "text": text})
    return out


def nl_composition_report(session=None) -> Dict[str, object]:
    """The declared benchmark, the harvest check and the eight marks."""
    if session is None:
        from ..runtime.session import GeometricSession
        session = GeometricSession()
    h = dh.harvest()
    verification = dh.verify_harvest(h)
    counts_raw = dh.source_counts(h)
    counts = {
        "prose": counts_raw.get("prose", 0),
        "yaml": counts_raw.get("yaml", 0),
        "physics": counts_raw.get("physics", 0),
        "chemistry": counts_raw.get("chemistry", 0),
        "molecules": counts_raw.get("molecules", 0),
        "mathematics": counts_raw.get("mathematics", 0),
        "harmonics": counts_raw.get("harmonics", 0),
        "lexicon": counts_raw.get("lexicon", 0),
        "units": counts_raw.get("units", 0),
        "laws": counts_raw.get("law", 0),
        "forms": counts_raw.get("form", 0),
        "facts": counts_raw.get("fact", 0),
        "measure_words": counts_raw.get("measure", 0),
        "derivations": counts_raw.get("derivation", 0),
    }
    minimum_gaps = {key: max(0, need - counts.get(key, 0))
                    for key, need in T.HARVEST_MINIMUMS.items()}
    records = h.all_records()
    rich = all(
        r.complete and bool(r.says.strip()) and bool(r.source)
        and len(r.facets) >= 2
        for r in records)
    h1 = rich and not any(minimum_gaps.values())
    h2 = bool(verification["ok"]) and (
        verification["checked"] == verification["records_total"]
        == verification["fresh_total"])
    dialogue_rows = _run_group(session, T.DIALOGUES, True)
    composition_rows = _run_group(session, T.COMPOSITION_DIALOGUES, True)
    paraphrase_rows = _run_group(session, T.PARAPHRASES, True)
    refusal_rows = _run_group(session, T.REFUSAL_CONTROLS, False)
    old_rows = _run_group(session, T.OLD_CONTROLS, True)
    m1 = all(row["passed"] for row in dialogue_rows)
    m2 = all(row["passed"] for row in composition_rows)
    m3 = all(row["passed"] for row in paraphrase_rows)
    r1 = all(row["passed"] for row in refusal_rows if row["id"] in
             ("R1", "R2", "R3", "R4"))
    r2 = all(row["passed"] for row in refusal_rows if row["id"] in
             ("R5", "R6", "R7", "R8"))
    o1 = all(row["passed"] for row in old_rows)
    marks = {"H1": h1, "H2": h2, "M1": m1, "M2": m2, "M3": m3,
             "R1": r1, "R2": r2, "O1": o1}
    met = [m for m in T.MARKS if marks[m]]
    missed = [m for m in T.MARKS if not marks[m]]
    return {
        "phase": T.PHASE,
        "marks_declared": list(T.MARKS),
        "marks": marks,
        "marks_met": met,
        "marks_missed": missed,
        "held": len(met),
        "of": len(T.MARKS),
        "harvest": {
            "counts": counts,
            "minima": dict(T.HARVEST_MINIMUMS),
            "minimum_gaps": minimum_gaps,
            "records_total": len(records),
            "all_rich": rich,
            "verification": verification,
        },
        "groups": {
            "dialogue": dialogue_rows,
            "composition": composition_rows,
            "paraphrase": paraphrase_rows,
            "refusal": refusal_rows,
            "old": old_rows,
        },
        "source_digest": module_digest(),
    }


def measure() -> Dict[str, object]:
    return nl_composition_report()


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
    live = module_digest()
    if stored is None:
        return {"present": False, "fresh": False, "live_digest": live,
                "stored_digest": None, "verdict": "absent"}
    same = stored.get("source_digest") == live
    return {"present": True, "fresh": same, "live_digest": live,
            "stored_digest": stored.get("source_digest"),
            "verdict": "fresh" if same else "stale"}


def current() -> Optional[Dict[str, object]]:
    stored = measurements()
    if stored is None or stored.get("source_digest") != module_digest():
        return None
    return stored


if __name__ == "__main__":          # pragma: no cover
    print(f"wrote {write_measurements()}")
