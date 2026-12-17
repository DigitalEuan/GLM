"""``glm_universal.reasoning.definition_harvest`` -- deterministic meanings
already held by the repository, harvested with their full facets and sources.

*Created 15 December 2026 (Phase 302; the harvest is declared in
``studies/NL_COMPOSITION_STUDY.md`` and measured by
``reasoning/nl_composition.py``).*

*Last altered 17 December 2026 (Phase 318: YAML non-scalar node records join
the language harvest as kind ``yaml``; the earlier prose and YAML records are
unchanged).*

*Last altered 17 December 2026 (Phase 316: YAML anchors-and-aliases slice
records join the language harvest as kind ``yaml``; the earlier prose and YAML
records are unchanged).*

*Last altered 16 December 2026 (Phase 308: general YAML scalar-path records
join the language harvest as kind ``yaml``; the earlier prose and YAML records
are unchanged).*

*Last altered 16 December 2026 (Phase 307: later-paragraph blockquoted
prose records join the language harvest; the earlier prose and YAML records
are unchanged).*

*Last altered 16 December 2026 (Phase 306: notation-line and fenced
equation-block prose records join the language harvest; the earlier prose and
YAML records are unchanged).*

*Last altered 16 December 2026 (Phase 305 review: a trailing period on a
prose gloss is not printed before the column-3 separator, so a punctuated
bullet reads cleanly beside its extras; no record changes).*

*Last altered 16 December 2026 (Phase 305: definition-table rows and
plain-term colon bullets join the prose harvest with their extra columns
rendered; the earlier prose and YAML records are unchanged).*

*Last altered 16 December 2026 (Phase 304 review: the language harvest helper
is named for what it reads, prose and YAML; the reader and the renderer use
the declared study field list).*

*Last altered 16 December 2026 (Phase 304: bold-term prose definitions and
YAML records -- study manifests and one packing witness -- join the harvest as
kinds ``prose`` and ``yaml``, with their addresses and a live source check; the
structured 1,213 records are unchanged).*

*Last altered 16 December 2026 (Phase 303: prose definitions from the declared
supplied document join the harvest as kind ``prose``, with the sentence address
and a live source check; the structured 1,213 records are unchanged).*

*Last altered 16 December 2026 (review: the live check now compares every
field of a record, aliases are checked and formula/symbol aliases are
harvested, and ``refresh_harvest`` rebuilds from the live sources when called).*

A word is not a row in a list.  A harvested :class:`Meaning` carries the facets
that give the word its meaning in the GLM:

* a quantity's gloss, unit, symbol, domain and dimension, read from the
  physics register (726 rows);
* an element's symbol, atomic number, electron configuration, group block,
  standard state and period, read from the chemistry register (118 rows);
* a molecule's formula, composition, charge and elements, read from the
  molecule register (51 rows);
* a harmonic interval's exact ratio, degree and prime limit (28 rows), and a
  mathematical carrier's own exact attributes (22 rows);
* a semantic concept's part of speech, four relations and dimension, read
  from the lexicon register (149 rows);
* a unit's exact factor and the definition that makes it exact, read from
  ``semantic_plan.UNITS`` (17 rows);
* a law's equation and inputs (2 rows), a school form's operation, inputs and
  answer formula (21 rows), and a register fact's value and condition (4 rows);
* a measure word's scale position and exact reading in every comparison class,
  read from ``measure_view`` and ``comparison_classes`` (64 words).  For
  ``hot`` the classes read ``tea = 363 K`` and ``stellar_surface = 44000 K``;
  without a comparison class the word cannot decide a yes/no answer;
* an exact derived claim with its premises and re-derivation script (11 rows).

Nothing is copied twice (D21): every record names its source and the live
source check rebuilds it from that source.  No float is built (D7).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from functools import lru_cache
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from ..data_objects import comparison_classes as cc
from ..data_objects import physics as ph
from . import derive_rule as dr
from . import measure_view as mvw
from . import physics_laws as pl
from . import science_facts as sf
from . import school_forms as sch

__all__ = [
    "Meaning", "Harvest",     "normalise_term", "format_factor",
    "format_magnitude", "format_dimension", "harvest", "refresh_harvest",
    "verify_harvest", "meaning_records", "has_meaning", "render_meaning",
    "source_counts",
]


def normalise_term(text: str) -> str:
    """Lower-case, trim punctuation and collapse spaces."""
    text = (text or "").lower().replace("_", " ").replace("-", " ")
    text = text.strip(" \t\r\n.?!,;:")
    return " ".join(text.split())


def format_factor(value: Fraction) -> str:
    """An exact rational as an integer, an exact decimal, or ``n/d``."""
    if value.denominator == 1:
        return str(value.numerator)
    denominator, twos, fives = value.denominator, 0, 0
    while denominator % 2 == 0:
        denominator //= 2
        twos += 1
    while denominator % 5 == 0:
        denominator //= 5
        fives += 1
    if denominator == 1:
        places = max(twos, fives)
        scaled = abs(value) * 10 ** places
        whole, part = divmod(scaled.numerator // scaled.denominator,
                             10 ** places)
        sign = "-" if value < 0 else ""
        return (sign + f"{whole}.{part:0{places}d}").rstrip("0").rstrip(".")
    return f"{value.numerator}/{value.denominator}"


def format_magnitude(value: Fraction, unit: str = "") -> str:
    """An exact magnitude with its unit when one is given."""
    body = format_factor(value)
    return f"{body} {unit}".strip()


def format_dimension(exponents: Sequence[object]) -> str:
    """Render a ten-coordinate EXT10 vector as the register's string."""
    return ph.dimension_string(tuple(Fraction(x) for x in exponents))


@dataclass(frozen=True)
class Meaning:
    """One harvested meaning record with provenance and real meaning facets."""

    term: str
    kind: str
    source: str
    says: str
    facets: Tuple[Tuple[str, str], ...] = ()
    relations: Tuple[Tuple[str, str], ...] = ()
    unit: str = ""
    dimension: str = ""
    condition: str = ""
    symbol: str = ""
    formula: str = ""
    inputs: Tuple[str, ...] = ()
    value: str = ""
    context: str = ""
    missing: Tuple[str, ...] = ()
    complete: bool = True
    ref: str = ""
    register: str = ""
    context_required: bool = False

    def facet_map(self) -> Dict[str, str]:
        return dict(self.facets)

    def facet(self, name: str) -> str:
        return self.facet_map().get(name, "")

    def as_dict(self) -> Dict[str, object]:
        return {
            "term": self.term, "kind": self.kind, "source": self.source,
            "says": self.says, "facets": [list(x) for x in self.facets],
            "relations": [list(x) for x in self.relations],
            "unit": self.unit, "dimension": self.dimension,
            "condition": self.condition, "symbol": self.symbol,
            "formula": self.formula, "inputs": list(self.inputs),
            "value": self.value, "context": self.context,
            "missing": list(self.missing), "complete": self.complete,
            "context_required": self.context_required,
        }


@dataclass
class Harvest:
    """Every record, its index by term and the aliases it admits."""

    records: Dict[str, Tuple[Meaning, ...]] = field(default_factory=dict)
    aliases: Dict[str, str] = field(default_factory=dict)
    counts: Dict[str, int] = field(default_factory=dict)
    records_total: int = 0

    def records_for(self, words: str) -> Tuple[Meaning, ...]:
        term = self.term_of(words)
        return self.records.get(term, ()) if term else ()

    def term_of(self, words: str) -> Optional[str]:
        w = normalise_term(words)
        if not w:
            return None
        if w in self.records:
            return w
        if w in self.aliases:
            return self.aliases[w]
        # Try without leading articles and class words, then singular.
        stripped = w
        for lead in ("the element ", "the quantity ", "the molecule ",
                     "the unit ", "the word ", "the term ", "the law ",
                     "the formula for ", "the ", "a ", "an "):
            if stripped.startswith(lead):
                candidate = stripped[len(lead):].strip()
                if candidate in self.records:
                    return candidate
                if candidate in self.aliases:
                    return self.aliases[candidate]
        if w.endswith("s") and len(w) > 3:
            candidate = w[:-1]
            if candidate in self.records:
                return candidate
            if candidate in self.aliases:
                return self.aliases[candidate]
        return None

    def terms(self) -> Tuple[str, ...]:
        return tuple(sorted(self.records))

    def all_records(self) -> Tuple[Meaning, ...]:
        out: List[Meaning] = []
        for term in sorted(self.records):
            out.extend(self.records[term])
        return tuple(out)

    def add(self, record: Meaning) -> None:
        self.records.setdefault(record.term, ())
        self.records[record.term] = self.records[record.term] + (record,)

    def alias(self, alias: str, term: str) -> None:
        a = normalise_term(alias)
        if not a or a in self.records or a == term:
            return
        previous = self.aliases.get(a)
        if previous is not None and previous != term:
            self.aliases[a] = ""            # ambiguous: do not ground it
            return
        self.aliases[a] = term


def _physics_number(value: object) -> str:
    if isinstance(value, Fraction):
        return str(value)
    return str(value)


def _register_name(name: str) -> str:
    return name.replace("_", " ").lower()


def _harvest_registers(h: Harvest) -> None:
    from . import escalation as esc
    for register in esc.REGISTERS:
        for obj in esc._register_loader(register)():
            attrs = dict(getattr(obj, "attributes", {}) or {})
            if register == "physics":
                facets = tuple(
                    (key, str(attrs[key])) for key in
                    ("gloss", "unit", "symbol", "domain_name",
                     "dimension_ext10", "dimension_si7")
                    if attrs.get(key) not in (None, ""))
                if attrs.get("si7_projection_lossy"):
                    facets += (("si7_projection_lossy", "True"),)
                says = (
                    f"{attrs.get('gloss', obj.name)}: quantity in "
                    f"{attrs.get('domain_name', 'unknown domain')}; symbol "
                    f"{attrs.get('symbol', '')}; measured in "
                    f"{attrs.get('unit', '')}; dimension "
                    f"{attrs.get('dimension_ext10', '')}")
                complete = all(attrs.get(k) not in (None, "") for k in
                               ("gloss", "unit", "symbol", "domain_name",
                                "dimension_ext10", "dimension_si7"))
                record = Meaning(
                    term=_register_name(obj.name), kind="quantity",
                    source=f"registers.physics:{obj.name}", says=says,
                    facets=facets, unit=str(attrs.get("unit", "")),
                    dimension=str(attrs.get("dimension_ext10", "")),
                    symbol=str(attrs.get("symbol", "")), complete=complete,
                    ref=obj.name, register=register)
            elif register == "chemistry":
                fields = ("name", "z", "electron_configuration", "group_block",
                          "standard_state", "period")
                facets = tuple((key, str(attrs[key])) for key in fields
                               if attrs.get(key) not in (None, ""))
                complete = all(attrs.get(k) not in (None, "") for k in fields)
                says = (
                    f"element {attrs.get('name', obj.name)} (symbol "
                    f"{obj.name}), atomic number {attrs.get('z', '')}, "
                    f"electron configuration "
                    f"{attrs.get('electron_configuration', '')}, group block "
                    f"{attrs.get('group_block', '')}, standard state "
                    f"{attrs.get('standard_state', '')}, period "
                    f"{attrs.get('period', '')}")
                term = normalise_term(str(attrs.get("name", obj.name)))
                record = Meaning(
                    term=term, kind="element",
                    source=f"registers.chemistry:{obj.name}", says=says,
                    facets=facets, symbol=str(obj.name), complete=complete,
                    ref=obj.name, register=register)
            elif register == "molecules":
                composition = attrs.get("composition", {})
                if isinstance(composition, Mapping):
                    comp_text = ", ".join(
                        f"{k}: {v}" for k, v in composition.items())
                else:
                    comp_text = str(composition)
                elements = attrs.get("elements", ())
                elem_text = ", ".join(str(x) for x in elements)
                facets = (
                    ("formula", str(attrs.get("formula", ""))),
                    ("composition", comp_text),
                    ("charge", str(attrs.get("charge", ""))),
                    ("hill_formula", str(attrs.get("hill_formula", ""))),
                    ("elements", elem_text),
                )
                complete = all(attrs.get(k) not in (None, "") for k in
                               ("formula", "composition", "charge", "elements"))
                says = (
                    f"molecule {obj.name}: formula {attrs.get('formula', '')}; "
                    f"composition {comp_text}; charge "
                    f"{attrs.get('charge', '')}; elements {elem_text}; hill "
                    f"formula {attrs.get('hill_formula', '')}")
                record = Meaning(
                    term=_register_name(obj.name), kind="molecule",
                    source=f"registers.molecules:{obj.name}", says=says,
                    facets=facets, formula=str(attrs.get("formula", "")),
                    complete=complete, ref=obj.name, register=register)
            elif register == "harmonics":
                fields = ("ratio", "numerator", "denominator", "degree",
                          "prime_limit", "euler_gradus",
                          "product_complexity", "tet_step", "tet_error")
                facets = tuple((key, _physics_number(attrs[key]))
                               for key in fields
                               if attrs.get(key) is not None)
                complete = all(attrs.get(k) is not None for k in
                               ("ratio", "degree", "prime_limit"))
                says = (
                    f"musical interval {_register_name(obj.name)}: ratio "
                    f"{attrs.get('ratio', '')}, degree {attrs.get('degree', '')}, "
                    f"prime limit {attrs.get('prime_limit', '')}, Euler "
                    f"gradus {attrs.get('euler_gradus', '')}")
                record = Meaning(
                    term=_register_name(obj.name), kind="harmonic",
                    source=f"registers.harmonics:{obj.name}", says=says,
                    facets=facets, complete=complete, ref=obj.name,
                    register=register)
            elif register == "mathematics":
                facets = tuple((key, _physics_number(value))
                               for key, value in attrs.items())
                says = (
                    f"mathematical carrier {obj.name}: " +
                    ", ".join(f"{key} = {value}" for key, value in facets))
                record = Meaning(
                    term=_register_name(obj.name), kind="mathematics",
                    source=f"registers.mathematics:{obj.name}", says=says,
                    facets=facets, complete=bool(facets), ref=obj.name,
                    register=register)
            else:                           # lexicon
                triples = attrs.get("triples", ()) or ()
                relations = tuple((str(p), str(o)) for _s, p, o in triples)
                dims = attrs.get("physical_dims")
                dim = format_dimension(dims) if dims else ""
                pos = str(attrs.get("pos", ""))
                facets = [("pos", pos),
                          ("arity", str(attrs.get("arity", len(relations))))]
                if relations:
                    facets.append(("relations", ", ".join(
                        f"{p} {o}" for p, o in relations)))
                if dim:
                    facets.append(("dimension", dim))
                says = (
                    f"{normalise_term(str(obj.name))} ({pos or 'concept'}): " +
                    (", ".join(f"{p} {o}" for p, o in relations)
                     if relations else "no relations") +
                    (f"; dimension {dim}" if dim else
                     "; no physical dimension"))
                record = Meaning(
                    term=normalise_term(str(obj.name)), kind="concept",
                    source=f"registers.lexicon:{obj.name}", says=says,
                    facets=tuple(facets), relations=relations,
                    dimension=dim, complete=bool(pos and relations),
                    ref=obj.name, register=register)
            h.add(record)
            if register == "chemistry":
                h.alias(str(obj.name), record.term)
            elif register == "molecules":
                h.alias(str(attrs.get("formula", "")), record.term)
                h.alias(str(attrs.get("hill_formula", "")), record.term)


def _harvest_units(h: Harvest) -> None:
    from ..runtime import semantic_plan as sp
    canonical = {"length": "metre", "mass": "kilogram", "time": "second"}
    axes = {"length": "L", "mass": "M", "time": "T"}
    for unit in sp.UNITS:
        factor_text = format_factor(unit.factor)
        base = canonical[unit.quantity]
        says = (f"unit of {unit.quantity}: 1 {unit.name} = {factor_text} "
                f"{base} ({unit.source})")
        facets = (("quantity", unit.quantity),
                  ("factor", f"{unit.factor.numerator}/"
                             f"{unit.factor.denominator}"),
                  ("definition", unit.source))
        record = Meaning(
            term=normalise_term(unit.name), kind="unit",
            source=f"semantic_plan.UNITS:{unit.name}", says=says,
            facets=facets, unit=base, dimension=axes[unit.quantity],
            symbol=unit.name, value=factor_text, condition=unit.source,
            complete=bool(unit.factor > 0 and unit.source), ref=unit.name,
            register="units")
        h.add(record)
        h.alias(unit.plural, record.term)


def _harvest_laws_and_forms(h: Harvest) -> None:
    for law_id, law in pl.LAWS.items():
        facets = [("equation", law.says),
                  ("takes", ", ".join(law.takes)),
                  ("answers", law.answers)]
        if law.divisor:
            facets.append(("divisor", law.divisor))
        record = Meaning(
            term=normalise_term(law_id), kind="law",
            source=f"physics_laws:{law.id}", says=law.says,
            facets=tuple(facets), inputs=tuple(law.takes),
            formula=law.answers, complete=bool(law.says and law.takes),
            ref=law.id)
        h.add(record)
    for form in sch.FORMS:
        term = normalise_term(form.id)
        facets = [("says", form.says),
                  ("formula", form.answers),
                  ("takes", ", ".join(form.takes))]
        if form.consumes:
            facets.append(("reads_words", ", ".join(form.consumes)))
        record = Meaning(
            term=term, kind="form",
            source=f"school_forms:{form.id}", says=form.says,
            facets=tuple(facets), inputs=tuple(form.takes),
            formula=form.answers, complete=bool(form.says and form.takes),
            ref=form.id)
        h.add(record)
        h.alias(form.id.replace("-", " "), term)


def _harvest_facts(h: Harvest) -> None:
    for fact in sf.FACTS:
        value = sf.value(fact)
        if fact.shape == "atomic-number-particle":
            term = normalise_term(fact.value or "atomic number particle")
        else:
            term = normalise_term(fact.subject or fact.id)
        facets = [("value", value),
                  ("condition", fact.condition or "unconditional"),
                  ("source", fact.source)]
        says = fact.says if not fact.condition else (
            f"{fact.says} (at {fact.condition})")
        record = Meaning(
            term=term, kind="fact",
            source=f"science_facts:{fact.id}", says=says,
            facets=tuple(facets), value=value, condition=fact.condition,
            complete=bool(value and fact.says), ref=fact.id)
        h.add(record)


def _harvest_measure_words(h: Harvest) -> None:
    for word in mvw.degree_words():
        try:
            entry = mvw.word_by_name(word)
        except mvw.MeasureBoundary:
            continue
        if not entry.scaled or entry.quantity is None:
            continue
        position = entry.position
        assert position is not None
        classes = cc.classes_for_quantity(entry.quantity)
        facets: List[Tuple[str, str]] = [
            ("quantity", entry.quantity),
            ("position", str(position)),
        ]
        parts: List[str] = []
        dimension = ""
        for klass in classes:
            reading = mvw.read(word, klass.name)
            if not dimension:
                dimension = reading.dimension
            magnitude = format_magnitude(reading.magnitude, reading.unit)
            facets.append((f"reading:{klass.name}", magnitude))
            parts.append(f"{klass.name} = {magnitude}")
        says = (
            f"measure word {word}: position {position} on the "
            f"{entry.quantity} scale; comparison classes and exact readings: "
            + "; ".join(parts) +
            "; a comparison class is required to decide a use")
        relations = tuple(mvw.measure_relations(word))
        record = Meaning(
            term=normalise_term(word), kind="measure",
            source=f"measure_view:{word}", says=says, facets=tuple(facets),
            relations=relations, dimension=dimension,
            unit=classes[0].unit if classes else "", context="comparison class",
            missing=("comparison class",), complete=bool(classes),
            ref=word, context_required=True)
        h.add(record)


def _harvest_derivations(h: Harvest) -> None:
    for row in dr.DECLARED:
        value = (f"{row.value.numerator}/{row.value.denominator}"
                 if row.value is not None else "")
        premises = ", ".join(f"{k} = {v}" for k, v in row.premises.items())
        facets = [("claim", row.claim),
                  ("premises", premises),
                  ("value", value or "refusal"),
                  ("produced_by", row.produced_by)]
        if row.refuses:
            facets.append(("refuses", row.refuses))
        if row.rederive:
            facets.append(("rederive", "fresh interpreter script present"))
        record = Meaning(
            term=normalise_term(row.id), kind="derivation",
            source=f"derive_rule:{row.id}", says=row.claim,
            facets=tuple(facets), value=value, condition=row.refuses,
            complete=bool(row.claim and row.premises and row.rederive),
            ref=row.id)
        h.add(record)


def _harvest_language(h: Harvest) -> None:
    """Read the declared prose and YAML language sources with addresses."""
    from . import language_sources as ls
    from . import prose_codeblocks as pc
    from . import prose_definitions as pd
    from . import prose_paragraphs as pp
    from . import prose_shapes as ps
    from . import yaml_aliases as ya
    from . import yaml_grammar as yg
    from . import yaml_nodes as yn
    rows = (tuple(pd.extract_records())
            + tuple(ls.extract_prose_records())
            + tuple(ps.extract_records())
            + tuple(pc.extract_records())
            + tuple(pp.extract_records()))
    for row in rows:
        facets = (("gloss", row["gloss"]),
                  ("address", row["address"]),
                  ("pattern", row["pattern"])) + tuple(row.get("facets", ()))
        record = Meaning(
            term=normalise_term(row["term"]), kind="prose",
            source=row["source"], says=row["says"],
            facets=facets,
            complete=bool(row["gloss"] and row["address"] and row["says"]),
            ref=row["address"])
        h.add(record)
    yaml_rows = (tuple(ls.extract_yaml_records())
                 + tuple(yg.extract_records())
                 + tuple(ya.extract_records())
                 + tuple(yn.extract_records()))
    for row in yaml_rows:
        facets = (("gloss", row["gloss"]),
                  ("address", row["address"]),
                  ("pattern", row["pattern"])) + tuple(row.get("facets", ()))
        record = Meaning(
            term=normalise_term(row["term"]), kind="yaml",
            source=row["source"], says=row["says"], facets=facets,
            complete=bool(row.get("complete", True) and row["gloss"]
                          and row["address"] and row["says"]),
            ref=row["address"])
        h.add(record)


def _harvest() -> Harvest:
    h = Harvest()
    _harvest_registers(h)
    _harvest_units(h)
    _harvest_laws_and_forms(h)
    _harvest_facts(h)
    _harvest_measure_words(h)
    _harvest_derivations(h)
    _harvest_language(h)
    counts: Dict[str, int] = {}
    for term, records in h.records.items():
        for record in records:
            key = record.register if record.register else record.kind
            counts[key] = counts.get(key, 0) + 1
    h.counts = counts
    h.records_total = sum(counts.values())
    return h


@lru_cache(maxsize=1)
def harvest() -> Harvest:
    """The live harvest, cached from the source modules on first use."""
    return _harvest()


def refresh_harvest() -> Harvest:
    """Discard the process cache and rebuild from the live source modules."""
    harvest.cache_clear()
    return harvest()


def meaning_records(harvested: Harvest, words: str) -> Tuple[Meaning, ...]:
    """Every record a term names, in source order."""
    return harvested.records_for(words)


def has_meaning(harvested: Harvest, words: str) -> bool:
    return bool(meaning_records(harvested, words))


def source_counts(harvested: Optional[Harvest] = None) -> Dict[str, int]:
    h = harvested if harvested is not None else harvest()
    return dict(h.counts)


def _record_key(record: Meaning) -> Tuple[object, ...]:
    """Every harvested field, so a changed field fails the live check."""
    return (
        record.term, record.kind, record.source, record.says, record.facets,
        record.relations, record.unit, record.dimension, record.condition,
        record.symbol, record.formula, record.inputs, record.value,
        record.context, record.missing, record.complete, record.ref,
        record.register, record.context_required,
    )


def verify_harvest(harvested: Optional[Harvest] = None) -> Dict[str, object]:
    """Rebuild every record from its live source and check the harvest.

    A record fails when its source is empty, its meaning is empty, its
    declared meaning facets are missing, or a fresh harvest from the source
    modules no longer agrees with it in any field.  Aliases must point to a
    held term.  Derivations are also re-run in a fresh interpreter.  No stored
    copy of a value exists to go stale.
    """
    h = harvested if harvested is not None else harvest()
    failures: List[str] = []
    records = h.all_records()
    if not records:
        failures.append("the harvest holds no records")
    for record in records:
        if not record.source:
            failures.append(f"{record.term} ({record.kind}): no source")
        if not record.says.strip():
            failures.append(f"{record.term} ({record.kind}): empty meaning")
        if not record.complete:
            failures.append(f"{record.term} ({record.kind}): incomplete")
        if record.kind == "quantity":
            if not (record.facet("gloss") and record.unit
                    and record.dimension and record.facet("domain_name")):
                failures.append(f"{record.term} ({record.kind}): "
                                f"missing a meaning facet")
        elif record.kind == "concept":
            if not record.relations:
                failures.append(f"{record.term} ({record.kind}): "
                                f"no relation")
        elif record.kind == "element":
            for key in ("name", "z", "electron_configuration",
                        "group_block", "standard_state", "period"):
                if not record.facet(key):
                    failures.append(f"{record.term} ({record.kind}): "
                                    f"missing {key}")
        elif record.kind == "molecule":
            for key in ("formula", "composition", "charge", "elements"):
                if not record.facet(key):
                    failures.append(f"{record.term} ({record.kind}): "
                                    f"missing {key}")
        elif record.kind == "measure":
            if not record.context_required or not record.missing:
                failures.append(f"{record.term} ({record.kind}): "
                                f"context requirement missing")
            if not any(k.startswith("reading:") for k, _v in record.facets):
                failures.append(f"{record.term} ({record.kind}): "
                                f"no contextual reading")
        elif record.kind == "prose":
            for key in ("gloss", "address", "pattern"):
                if not record.facet(key):
                    failures.append(f"{record.term} ({record.kind}): "
                                    f"missing {key}")
            if record.ref != record.facet("address"):
                failures.append(f"{record.term} ({record.kind}): "
                                f"address does not match its source")
            if not record.source.startswith("prose:"):
                failures.append(f"{record.term} ({record.kind}): "
                                f"source is not a prose source")
        elif record.kind == "yaml":
            for key in ("gloss", "address", "pattern"):
                if not record.facet(key):
                    failures.append(f"{record.term} ({record.kind}): "
                                    f"missing {key}")
            if record.ref != record.facet("address"):
                failures.append(f"{record.term} ({record.kind}): "
                                f"address does not match its source")
            if not record.source.startswith("yaml:"):
                failures.append(f"{record.term} ({record.kind}): "
                                f"source is not a yaml source")
    for alias, target in sorted(h.aliases.items()):
        if target and target not in h.records:
            failures.append(f"alias {alias}: target {target!r} is not held")
    fresh = _harvest()
    fresh_by_key = {_record_key(r) for r in fresh.all_records()}
    for record in records:
        if _record_key(record) not in fresh_by_key:
            failures.append(f"{record.source}: live source check disagrees")
    for row in dr.DECLARED:
        got = dr.verify(row)
        if got.status == "refused":
            failures.append(f"derive_rule:{row.id}: {got.detail}")
    return {
        "checked": len(records),
        "failed": failures,
        "ok": not failures,
        "counts": source_counts(h),
        "records_total": len(records),
        "fresh_total": fresh.records_total,
        "derivations_rechecked": len(dr.DECLARED),
    }


def _unique(values: Iterable[str]) -> Tuple[str, ...]:
    return tuple(dict.fromkeys(x for x in values if x))


def _join_facets(records: Sequence[Meaning]) -> str:
    """Render the full meaning of a term from all of its source records."""
    chunks: List[str] = []
    sources: List[str] = []
    concept_relations: List[str] = []
    measured_words: List[Meaning] = []
    for record in records:
        sources.append(record.source)
        if record.kind == "quantity":
            chunks.append(
                f"{record.facet('gloss')}: quantity; symbol "
                f"{record.symbol}; unit {record.unit}; dimension "
                f"{record.dimension}; domain {record.facet('domain_name')}")
        elif record.kind == "element":
            chunks.append(
                f"element {record.facet('name')} (symbol {record.symbol}): "
                f"atomic number {record.facet('z')}; electron configuration "
                f"{record.facet('electron_configuration')}; group block "
                f"{record.facet('group_block')}; standard state "
                f"{record.facet('standard_state')}; period "
                f"{record.facet('period')}")
        elif record.kind == "molecule":
            chunks.append(
                f"molecule: formula {record.facet('formula')}; composition "
                f"{record.facet('composition')}; charge "
                f"{record.facet('charge')}; elements "
                f"{record.facet('elements')}; hill formula "
                f"{record.facet('hill_formula')}")
        elif record.kind == "concept":
            for predicate, obj in record.relations:
                concept_relations.append(f"{predicate} {obj}")
            dim = f"; dimension {record.dimension}" if record.dimension else ""
            chunks.append(f"concept ({record.facet('pos')}){dim}")
        elif record.kind == "unit":
            chunks.append(
                f"unit of {record.facet('quantity')}: 1 {record.symbol} = "
                f"{record.value} {record.unit} ({record.condition})")
        elif record.kind == "law":
            chunks.append(
                f"law: {record.facet('equation')}; takes "
                f"{record.facet('takes')}; answers {record.facet('answers')}")
        elif record.kind == "form":
            chunks.append(
                f"operation: {record.facet('says')}; formula "
                f"{record.facet('formula')}; takes {record.facet('takes')}")
        elif record.kind == "fact":
            chunks.append(f"fact: {record.says}")
        elif record.kind == "measure":
            measured_words.append(record)
        elif record.kind == "prose":
            gloss = record.facet("gloss").rstrip()
            if gloss.endswith("."):
                gloss = gloss[:-1]
            parts = []
            for key, value in record.facets:
                if key in ("gloss", "address", "pattern") or not value:
                    continue
                parts.append(f"{key.replace('_', ' ')}: {value}")
            if parts:
                chunks.append(
                    f"prose definition ({record.facet('pattern')}): "
                    f"{gloss}; " + "; ".join(parts))
            else:
                chunks.append(
                    f"prose definition ({record.facet('pattern')}): "
                    f"{gloss}")
        elif record.kind == "yaml":
            gloss = record.facet("gloss")
            parts = []
            values = set()
            for key, value in record.facets:
                if key in ("gloss", "address", "pattern") or not value:
                    continue
                values.add(value)
                parts.append(f"{key.replace('_', ' ')}: {value}")
            if gloss and gloss not in values:
                parts.insert(0, gloss)
            if parts:
                chunks.append(
                    f"yaml record ({record.facet('pattern')}): "
                    + "; ".join(parts))
            else:
                chunks.append(
                    f"yaml record ({record.facet('pattern')}): {gloss}")
        elif record.kind in ("element", "harmonic", "mathematics",
                             "derivation"):
            chunks.append(record.says)
    if concept_relations:
        chunks.append("relations: " + ", ".join(concept_relations))
    for record in measured_words:
        readings = [f"{k[len('reading:'):]} = {v}"
                    for k, v in record.facets if k.startswith("reading:")]
        chunks.append(
            f"measure word on the {record.facet('quantity')} scale at "
            f"position {record.facet('position')}; comparison classes: " +
            ", ".join(k[len("reading:"):] for k, _v in record.facets
                      if k.startswith("reading:")) +
            "; readings: " + "; ".join(readings))
        if record.context_required:
            chunks.append(
                "a comparison class is required: the same word has different "
                "exact magnitudes in different contexts")
    if not chunks:
        chunks = [r.says for r in records]
    chunks = list(_unique(chunks))
    chunks.append("harvested: " + ", ".join(_unique(sources)))
    return "; ".join(chunks)


def render_meaning(harvested: Harvest, words: str) -> Optional[str]:
    """The full meaning of ``words``, or ``None`` when nothing is held."""
    records = harvested.records_for(words)
    if not records:
        return None
    term = harvested.term_of(words) or normalise_term(words)
    return f"{term}: " + _join_facets(records)
