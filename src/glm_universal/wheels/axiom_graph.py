"""``glm_universal.wheels.axiom_graph`` -- every declared wheel axiom in one
typed, inspectable graph.

*Created 14 December 2026 (Phase 266, D23: `axiom_graph.py` read; marks AC1 to
AC4 declared in §12 of `studies/CENT_WHEELS_STUDY.md` before the take).*

What it is
----------
A projection of what the tree already declares, and nothing more.  Four node
kinds and five edge kinds:

============== ===============================================================
``wheel``      one declared wheel (``W1``-``W15``, ``W16``-``W42``): 39
``axiom``      one declared equation, with its exact relation vector
``quantity``   a wheel-local quantity: ``W1.power`` and ``W5.power`` are two
               nodes unless a declared junction joins them
``dimension``  one exact eight-axis exponent vector, shared by its quantities
============== ===============================================================

``contains`` (wheel to axiom), ``mentions`` (axiom to quantity, with the exact
exponent), ``typed_as`` (quantity to dimension), ``junction`` (quantity to
quantity, only from the declared table) and ``non_identity`` (a declared
barrier).

Sources it reuses, never copies (D21)
------------------------------------
* the relations: :func:`glm_universal.wheels.cent_wheels.relation_vector_q`,
  the tree's one rational-exponent reader;
* the junction table, the non-identities, the sound edges and the identity
  classes: :mod:`glm_universal.wheels.quantity_graph`, the item's own table as
  the tree accepted it (a pair whose SI7 dimensions differ is refused there);
* the dimensions: the same module's one table per wheel.

A refused declaration is a **gap** row, never an invented edge: a junction whose
endpoint the tree does not hold, or which the tree refuses on dimensions,
produces no edge and says so.  The item's derivation and grounding layers are
named in §12 as not taken; this module reads the graph, it does not re-derive
what :mod:`glm_universal.engineering.domains` already derives.

Exact throughout (D7): ``int`` and ``Fraction``, never a float.
"""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from ..engineering.wheels import REFERENCE_AXES
from .cent_wheels import relation_vector_q
from .quantity_graph import (
    ALL_JUNCTIONS,
    JUNCTIONS,
    NON_IDENTITIES,
    _dimension_tables,
    audit,
    classes,
    dimension_gaps,
    edges,
    may_identify,
    quantities_by_wheel,
)

__all__ = [
    "SCHEMA", "AXES", "declared_wheels", "fraction_text", "dimension_text",
    "dimension_id", "build", "render_text", "resolve_quantity",
    "quantity_record", "counts", "check",
]

SCHEMA = "glm-axiom-graph/1"
#: The eight axes of every declared dimension table.
AXES: Tuple[str, ...] = tuple(REFERENCE_AXES)


def declared_wheels() -> Tuple[Any, ...]:
    """Every declared wheel, registry first, in the tree's own order."""
    from . import ALL_WHEELS
    from .cent_wheels import CENT_WHEELS

    return tuple(ALL_WHEELS) + tuple(CENT_WHEELS)


def fraction_text(value: Any) -> str:
    """An exact exponent as ``n/d``."""
    item = Fraction(value)
    return f"{item.numerator}/{item.denominator}"


def dimension_text(values: Iterable[Any]) -> str:
    """The eight-axis vector as text, zero axes left out (``"1"`` if none)."""
    parts = []
    for axis, value in zip(AXES, values):
        text = fraction_text(value)
        if text != "0/1":
            parts.append(f"{axis}^{text}")
    return " ".join(parts) or "1"


def dimension_id(values: Iterable[Any]) -> str:
    """One node id per exact vector, so equal vectors share one node."""
    return "dimension:" + dimension_text(values).replace(" ", "_")


# ===========================================================================
# 1.  THE GRAPH
# ===========================================================================

@lru_cache(maxsize=1)
def build() -> Dict[str, Any]:
    """The flattened graph: its nodes, its edges and its declared-coverage gaps."""
    tables = _dimension_tables()
    nodes: List[Dict[str, Any]] = []
    edge_rows: List[Dict[str, Any]] = []
    gaps: List[Dict[str, Any]] = []
    by_id: Dict[str, Dict[str, Any]] = {}
    quantity_ids: Dict[Tuple[str, str], str] = {}
    shared: Dict[str, set] = {}

    def add_node(node: Dict[str, Any]) -> bool:
        if node["id"] in by_id:
            return False
        by_id[node["id"]] = node
        nodes.append(node)
        return True

    def add_edge(kind: str, source: str, target: str,
                 data: Mapping[str, Any]) -> None:
        edge_rows.append({"kind": kind, "source": source, "target": target,
                          "data": dict(data)})

    def add_quantity(wheel_id: str, name: str, declared: bool) -> str:
        key = (wheel_id, name)
        if key in quantity_ids:
            return quantity_ids[key]
        qid = f"quantity:{wheel_id}:{name}"
        vector = tables.get(wheel_id, {}).get(name)
        add_node({
            "id": qid, "kind": "quantity", "label": f"{wheel_id}.{name}",
            "data": {
                "wheel": wheel_id, "name": name, "declared": declared,
                "dimension": dimension_id(vector) if vector is not None else None,
                "dimension_text": (dimension_text(vector)
                                   if vector is not None else None),
            },
        })
        quantity_ids[key] = qid
        if vector is None:
            gaps.append({
                "kind": "missing-dimension", "wheel": wheel_id,
                "quantity": name, "quantity_id": qid,
                "detail": (f"{wheel_id}.{name} has no declared SI vector, so it "
                           "has no typed_as edge"),
            })
        else:
            did = dimension_id(vector)
            add_node({
                "id": did, "kind": "dimension", "label": dimension_text(vector),
                "data": {"axes": list(AXES),
                         "exponents": [fraction_text(x) for x in vector],
                         "text": dimension_text(vector)},
            })
            add_edge("typed_as", qid, did,
                     {"dimension_text": dimension_text(vector)})
        return qid

    for wheel in declared_wheels():
        wheel_id = f"wheel:{wheel.id}"
        add_node({
            "id": wheel_id, "kind": "wheel",
            "label": f"{wheel.id} — {wheel.title}",
            "data": {"wheel": wheel.id, "title": wheel.title,
                     "axioms": len(wheel.axioms)},
        })
        table = tables.get(wheel.id, {})
        for name in table:
            add_quantity(wheel.id, name, True)
            shared.setdefault(name, set()).add(wheel.id)

        for index, equation in enumerate(wheel.axioms):
            axiom_id = f"axiom:{wheel.id}:{index:02d}"
            try:
                relation = relation_vector_q(equation)
            except (TypeError, ValueError) as exc:
                gaps.append({
                    "kind": "invalid-axiom", "wheel": wheel.id,
                    "index": index, "equation": equation, "detail": str(exc),
                })
                continue
            named = {name: fraction_text(value)
                     for name, value in relation.items()
                     if not str(name).startswith("#")}
            scalars = {str(name): fraction_text(value)
                       for name, value in relation.items()
                       if str(name).startswith("#")}
            add_node({
                "id": axiom_id, "kind": "axiom", "label": equation,
                "data": {"wheel": wheel.id, "index": index,
                         "equation": equation, "relation": named,
                         "scalars": scalars},
            })
            add_edge("contains", wheel_id, axiom_id,
                     {"wheel": wheel.id, "index": index, "equation": equation})
            for name, exponent in named.items():
                quantity_id = add_quantity(wheel.id, name, name in table)
                add_edge("mentions", axiom_id, quantity_id,
                         {"exponent": exponent, "quantity": name})

    # Only the declarations the tree accepted become edges.  The refusals keep
    # their own name, so a declared analogy never reads as an identity.
    reason_of = {frozenset((item.a, item.b)): item.reason
                 for item in ALL_JUNCTIONS}
    joined = 0
    for pair in edges():
        a, b = sorted(tuple(pair))
        source = f"quantity:{a[0]}:{a[1]}"
        target = f"quantity:{b[0]}:{b[1]}"
        if source not in by_id or target not in by_id:
            continue
        add_edge("junction", source, target,
                 {"wheel_a": a[0], "name_a": a[1], "wheel_b": b[0],
                  "name_b": b[1],
                  "reason": reason_of.get(pair, "")})
        joined += 1

    refused = 0
    for a, b, _da, _db in dimension_gaps():
        refused += 1
        gaps.append({
            "kind": "junction-dimension-gap",
            "wheel_a": a[0], "name_a": a[1], "wheel_b": b[0], "name_b": b[1],
            "detail": (f"declared junction refused: {a[0]}.{a[1]} and "
                       f"{b[0]}.{b[1]} have different SI7 dimensions, so it "
                       "adds no edge"),
        })
    held = quantities_by_wheel()
    report = audit()
    for item in report["dropped_junctions"]:
        refused += 1
        missing = [f"{x[0]}.{x[1]}" for x in (item.a, item.b)
                   if x[0] not in held or x[1] not in held[x[0]]]
        gaps.append({
            "kind": "junction-unknown-endpoint", "wheel_a": item.a[0],
            "name_a": item.a[1], "wheel_b": item.b[0], "name_b": item.b[1],
            "missing": missing,
            "detail": ("declared junction refused: the tree holds no "
                       + ", ".join(missing) + ", so it adds no edge"),
        })
    for pair in report["contradictions"]:
        refused += 1
        gaps.append({
            "kind": "junction-contradiction",
            "pair": ", ".join(sorted(f"{x[0]}.{x[1]}" for x in pair[0])),
            "detail": str(pair[1]),
        })

    barriers = 0
    for item in NON_IDENTITIES:
        known = [x for x in (item.a, item.b)
                 if x[0] in held and x[1] in held[x[0]]]
        if len(known) < 2:
            gaps.append({
                "kind": "non-identity-vacuous",
                "wheel_a": item.a[0], "name_a": item.a[1],
                "wheel_b": item.b[0], "name_b": item.b[1],
                "detail": ("declared non-identity names a quantity the tree "
                           "does not hold, so it guards nothing"),
            })
            continue
        barriers += 1
        add_edge("non_identity", f"quantity:{item.a[0]}:{item.a[1]}",
                 f"quantity:{item.b[0]}:{item.b[1]}",
                 {"wheel_a": item.a[0], "name_a": item.a[1],
                  "wheel_b": item.b[0], "name_b": item.b[1],
                  "reason": item.reason})

    nodes.sort(key=lambda item: (item["kind"], item["id"]))
    edge_rows.sort(key=lambda item: (item["kind"], item["source"], item["target"]))
    gaps.sort(key=lambda item: (item["kind"], str(item.get("wheel", "")),
                                str(item.get("quantity", ""))))

    counted = _count(nodes, edge_rows, gaps, joined, refused, barriers, shared)
    return {
        "schema": SCHEMA,
        "status": "complete" if not gaps else "partial",
        "source": "the declared wheels of this tree, their tables and the "
                  "declared junction table",
        "identity_policy": ("quantity nodes are wheel-local; only a junction "
                            "the tree accepted from the declared table "
                            "connects identities"),
        "counts": counted,
        "shared_names": sorted(name for name, wheels in shared.items()
                               if len(wheels) > 1),
        "nodes": nodes,
        "edges": edge_rows,
        "gaps": gaps,
        "claim": ("typed projection of the declared wheel axioms; not an axiom "
                  "proof, a cross-wheel derivation, a physical route or a "
                  "fabrication netlist"),
    }


def _count(nodes: Sequence[Mapping[str, Any]],
           edge_rows: Sequence[Mapping[str, Any]],
           gaps: Sequence[Mapping[str, Any]],
           joined: int, refused: int, barriers: int,
           names: Mapping[str, set]) -> Dict[str, int]:
    kinds: Dict[str, int] = {}
    for edge in edge_rows:
        kinds[edge["kind"]] = kinds.get(edge["kind"], 0) + 1
    node_kinds: Dict[str, int] = {}
    for node in nodes:
        node_kinds[node["kind"]] = node_kinds.get(node["kind"], 0) + 1
    return {
        "wheels": node_kinds.get("wheel", 0),
        "axioms": node_kinds.get("axiom", 0),
        "quantities": node_kinds.get("quantity", 0),
        "dimensions": node_kinds.get("dimension", 0),
        "contains": kinds.get("contains", 0),
        "mentions": kinds.get("mentions", 0),
        "typed_as": kinds.get("typed_as", 0),
        "junction_edges": joined,
        "junction_declared": len(JUNCTIONS),
        "junction_refused": refused,
        "non_identity_edges": barriers,
        "non_identity_declared": len(NON_IDENTITIES),
        "shared_names": len([name for name, wheels in names.items()
                             if len(wheels) > 1]),
        "gaps": len(gaps),
    }


def counts(graph: Optional[Mapping[str, Any]] = None) -> Dict[str, int]:
    """The graph's size, read from the graph."""
    return dict((build() if graph is None else graph)["counts"])


def render_text(graph: Optional[Mapping[str, Any]] = None) -> str:
    """The graph in a few lines, every row counted rather than summarised."""
    data = build() if graph is None else graph
    got = data["counts"]
    lines = [
        "GLOBAL AXIOM GRAPH",
        "=" * 72,
        f"schema: {data['schema']}   status: {data['status']}",
        (f"wheels: {got['wheels']}  axioms: {got['axioms']}  "
         f"quantities: {got['quantities']}  dimensions: {got['dimensions']}"),
        (f"edges: contains={got['contains']}  mentions={got['mentions']}  "
         f"typed_as={got['typed_as']}  junctions={got['junction_edges']}"
         f"/{got['junction_declared']}  non-identities={got['non_identity_edges']}"
         f"/{got['non_identity_declared']}"),
        f"identity: {data['identity_policy']}",
        f"shared names kept wheel-local: {got['shared_names']}",
        f"gaps: {len(data['gaps'])}   refused junction declarations: "
        f"{got['junction_refused']}",
    ]
    for gap in data["gaps"]:
        lines.append(f"  - {gap['kind']}: {gap['detail']}")
    return "\n".join(lines)


# ===========================================================================
# 2.  ONE QUANTITY'S READING
# ===========================================================================

class QuantityLookupError(ValueError):
    """A requested quantity is unknown or ambiguous."""


def resolve_quantity(reference: str,
                     graph: Optional[Mapping[str, Any]] = None) -> str:
    """One quantity node id from ``W1 power``, ``W1.power`` or a unique name."""
    data = build() if graph is None else graph
    text = str(reference).strip()
    if not text:
        raise QuantityLookupError("the quantity is empty")
    ids = {node["id"]: node for node in data["nodes"]
           if node["kind"] == "quantity"}
    if text in ids:
        return text
    if text.startswith("quantity:"):
        qid = text
    elif " " in text or "." in text:
        wheel, name = text.replace(".", " ").split(" ", 1)
        qid = f"quantity:{wheel.strip()}:{name.strip()}"
    else:
        matches = sorted(node["id"] for node in ids.values()
                         if node["data"]["name"] == text)
        if len(matches) == 1:
            return matches[0]
        if not matches:
            raise QuantityLookupError(
                f"unknown quantity {text!r}; qualify it with a wheel "
                "(for example W1.power)")
        raise QuantityLookupError(
            f"ambiguous quantity {text!r}; qualify it with a wheel "
            f"({', '.join(matches[:8])})")
    if qid not in ids:
        raise QuantityLookupError(f"unknown quantity {text!r}: no declared node")
    return qid


def quantity_record(reference: str,
                    graph: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]:
    """What the graph holds on one quantity: its wheel, its dimension, the
    axioms that mention it, and the quantities it is one variable with."""
    data = build() if graph is None else graph
    qid = resolve_quantity(reference, data)
    node = next(item for item in data["nodes"] if item["id"] == qid)
    axioms = {item["id"]: item for item in data["nodes"]
              if item["kind"] == "axiom"}
    mentions = []
    for edge in data["edges"]:
        if edge["kind"] != "mentions" or edge["target"] != qid:
            continue
        axiom = axioms[edge["source"]]
        mentions.append({
            "axiom": edge["source"], "equation": axiom["data"]["equation"],
            "exponent": edge["data"]["exponent"],
        })
    barrier = [edge for edge in data["edges"]
               if edge["kind"] == "non_identity"
               and qid in (edge["source"], edge["target"])]
    # The tree's identity table has a vertex for every quantity its axioms and
    # cases name.  A table-only quantity has none, and is a singleton: no
    # declared junction can join a vertex the table does not hold.
    group = classes().get((node["data"]["wheel"], node["data"]["name"])) \
        or ((node["data"]["wheel"], node["data"]["name"]),)
    return {
        "id": qid,
        "label": node["label"],
        "wheel": node["data"]["wheel"],
        "name": node["data"]["name"],
        "declared": node["data"]["declared"],
        "dimension": node["data"]["dimension"],
        "dimension_text": node["data"]["dimension_text"],
        "mentions": sorted(mentions, key=lambda item: item["axiom"]),
        "identity": [f"{wheel}.{name}" for wheel, name in group],
        "identity_wheels": list(dict.fromkeys(w for w, _ in group)),
        "joined": len({w for w, _ in group}) > 1,
        "non_identities": [f"{edge['data']['wheel_a']}.{edge['data']['name_a']}"
                           " ≠ "
                           f"{edge['data']['wheel_b']}.{edge['data']['name_b']}"
                           for edge in barrier],
    }


# ===========================================================================
# 3.  AC1 TO AC4, declared in §12 before this run
# ===========================================================================

def _exact_relation(equation: str) -> Dict[str, str]:
    """The named exponents of one equation, recomputed from its text."""
    return {name: fraction_text(value)
            for name, value in relation_vector_q(equation).items()
            if not str(name).startswith("#")}


def check() -> Dict[str, Any]:
    """The four marks of §12 that this graph carries, measured."""
    data = build()
    got = data["counts"]
    axioms = {node["id"]: node for node in data["nodes"]
              if node["kind"] == "axiom"}
    quantities = {node["id"]: node for node in data["nodes"]
                  if node["kind"] == "quantity"}
    dimensions = {node["id"]: node for node in data["nodes"]
                  if node["kind"] == "dimension"}

    # AC1: recompute every axiom's relation from its own text.
    mismatches = []
    for axiom_id, node in axioms.items():
        exact = _exact_relation(node["data"]["equation"])
        if exact != dict(node["data"]["relation"]):
            mismatches.append(axiom_id)
        carried = {edge["data"]["quantity"]: edge["data"]["exponent"]
                   for edge in data["edges"]
                   if edge["kind"] == "mentions" and edge["source"] == axiom_id}
        if carried != exact:
            mismatches.append(axiom_id)
    assert not mismatches, mismatches[:4]
    planted = dict(next(iter(axioms.values()))["data"]["relation"])
    planted[next(iter(planted))] = fraction_text(Fraction(1, 7))
    first = next(iter(axioms.values()))
    refused = _exact_relation(first["data"]["equation"]) != planted
    wheel_nodes = [node for node in data["nodes"] if node["kind"] == "wheel"]
    one_wheel_node = (got["wheels"] == len(declared_wheels())
                      and len({node["data"]["wheel"] for node in wheel_nodes})
                      == got["wheels"])
    ac1 = not mismatches and refused and one_wheel_node and got["axioms"] > 0

    # AC2: identity is wheel-local, and only the declared table joins.
    shared = data["shared_names"]
    per_name: Dict[str, set] = {}
    for node in quantities.values():
        per_name.setdefault(node["data"]["name"], set()).add(
            node["data"]["wheel"])
    distinct = all(
        len(per_name.get(name, ())) > 1
        and len([qid for qid, node in quantities.items()
                 if node["data"]["name"] == name]) == len(per_name[name])
        for name in shared)
    endpoints = {(node["data"]["wheel"], node["data"]["name"])
                 for node in quantities.values()}
    sound = []
    for edge in data["edges"]:
        if edge["kind"] != "junction":
            continue
        a = (edge["data"]["wheel_a"], edge["data"]["name_a"])
        b = (edge["data"]["wheel_b"], edge["data"]["name_b"])
        sound.append(a in endpoints and b in endpoints
                     and may_identify(a, b) is None)
    refused_rows = [gap for gap in data["gaps"]
                    if gap["kind"] in {"junction-dimension-gap",
                                       "junction-unknown-endpoint"}]
    accepted = {frozenset((edge["source"], edge["target"]))
                for edge in data["edges"] if edge["kind"] == "junction"}
    no_edge_for_refusal = all(
        frozenset((f"quantity:{gap['wheel_a']}:{gap['name_a']}",
                   f"quantity:{gap['wheel_b']}:{gap['name_b']}")) not in accepted
        for gap in refused_rows
        if gap.get("wheel_a") and gap.get("name_a"))
    table = classes()
    barriers_hold = all(
        table.get((edge["data"]["wheel_a"], edge["data"]["name_a"]))
        != table.get((edge["data"]["wheel_b"], edge["data"]["name_b"]))
        for edge in data["edges"] if edge["kind"] == "non_identity")
    ac2 = (distinct and all(sound) and no_edge_for_refusal and barriers_hold
           and len(shared) > 0 and got["junction_edges"] > 0
           and got["junction_refused"] > 0)

    # AC3: every quantity is typed exactly when the tree holds its vector.
    typed = {edge["source"] for edge in data["edges"] if edge["kind"] == "typed_as"}
    missing = {gap["quantity_id"] for gap in data["gaps"]
               if gap["kind"] == "missing-dimension"}
    ac3 = all(
        (qid in typed) == (node["data"]["dimension"] is not None)
        and (node["data"]["dimension"] is None
             or node["data"]["dimension"] in dimensions)
        for qid, node in quantities.items()
    ) and missing == {qid for qid, node in quantities.items()
                      if node["data"]["dimension"] is None}
    one_node_per_vector = len(dimensions) == len({node["data"]["text"]
                                                  for node in dimensions.values()})
    ac3 = ac3 and one_node_per_vector and got["typed_as"] > 0

    # AC4: the reading agrees with the tree's own identity classes.
    sample = {}
    agrees = True
    outside = 0
    for qid, node in quantities.items():
        record = quantity_record(qid, data)
        key = (node["data"]["wheel"], node["data"]["name"])
        expected = table.get(key)
        if expected is None:
            outside += 1
            expected = (key,)
        if [f"{w}.{n}" for w, n in expected] != record["identity"]:
            agrees = False
        if len(sample) < 4:
            sample[qid] = {"label": record["label"],
                           "dimension": record["dimension_text"],
                           "mentions": len(record["mentions"]),
                           "identity_wheels": record["identity_wheels"]}
    explained = sum(1 for qid in quantities
                    if quantity_record(qid, data)["mentions"]
                    or quantity_record(qid, data)["declared"])
    ac4 = agrees and explained == len(quantities) and len(quantities) > 0

    marks = {"AC1": ac1, "AC2": ac2, "AC3": ac3, "AC4": ac4}
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "counts": got,
        "mismatched_axioms": len(mismatches),
        "planted_exponent_refused": refused,
        "shared_names": shared,
        "outside_identity_table": outside,
        "refused_junctions": [
            {"pair": (f"{gap['wheel_a']}.{gap['name_a']} / "
                       f"{gap['wheel_b']}.{gap['name_b']}"),
             "kind": gap["kind"]}
            for gap in refused_rows],
        "sample": sample,
    }
