"""The item's flattened axiom graph, held where it stands (§12 of CENT_WHEELS).

`axiom_graph.py` projects every declared wheel axiom into one typed graph: wheel,
axiom, wheel-local quantity and dimension nodes, joined by `contains`,
`mentions`, `typed_as`, `junction` and `non_identity` edges.  This file holds the
four marks declared in §12 before the take.  Created 14 December 2026
(Phase 266).
"""

import argparse
from fractions import Fraction

from glm_universal.wheels import axiom_graph as ag
from glm_universal.wheels import quantity_graph as qg
from glm_universal.wheels.cent_wheels import relation_vector_q
from glm_universal import tools


def test_every_mention_carries_the_exponent_its_equation_gives():
    """AC1: the graph is a projection -- recomputed from each equation, not read."""
    graph = ag.build()
    counts = graph["counts"]
    assert counts["wheels"] == 39 == len(ag.declared_wheels())
    assert counts["axioms"] > 0 and counts["mentions"] > 0
    checked = 0
    for node in graph["nodes"]:
        if node["kind"] != "axiom":
            continue
        exact = {name: ag.fraction_text(value)
                 for name, value in relation_vector_q(
                     node["data"]["equation"]).items()
                 if not name.startswith("#")}
        carried = {name: ag.fraction_text(Fraction(value))
                   for name, value in node["data"]["relation"].items()}
        assert carried == exact, node["data"]["equation"]
        edges = {edge["data"]["quantity"]: edge["data"]["exponent"]
                 for edge in graph["edges"]
                 if edge["kind"] == "mentions" and edge["source"] == node["id"]}
        assert edges == exact, node["id"]
        checked += 1
    assert checked == counts["axioms"]
    got = ag.check()
    assert got["marks"]["AC1"] is True
    assert got["mismatched_axioms"] == 0
    assert got["planted_exponent_refused"] is True


def test_identity_stays_wheel_local_and_a_refusal_is_named():
    """AC2: shared names stay apart; a refused declaration adds no edge."""
    graph = ag.build()
    counts = graph["counts"]
    assert counts["shared_names"] > 0
    by_name = {}
    for node in graph["nodes"]:
        if node["kind"] == "quantity":
            by_name.setdefault(node["data"]["name"], set()).add(
                node["data"]["wheel"])
    for name in graph["shared_names"]:
        assert len(by_name[name]) > 1, name
    # the tree refuses a declared junction on two grounds; both are named.
    refused = [gap for gap in graph["gaps"]
               if gap["kind"] == "junction-dimension-gap"]
    assert refused, "no dimension refusal was reported"
    accepted = {frozenset((edge["source"], edge["target"]))
                for edge in graph["edges"] if edge["kind"] == "junction"}
    for gap in refused:
        pair = frozenset((f"quantity:{gap['wheel_a']}:{gap['name_a']}",
                          f"quantity:{gap['wheel_b']}:{gap['name_b']}"))
        assert pair not in accepted, gap["pair"] if "pair" in gap else gap
    # a declared analogy is refused on its own evidence, not silently joined.
    why = qg.may_identify(("W1", "voltage"), ("W20", "stress"))
    assert why is not None and "dimension gap" in why
    assert counts["junction_edges"] < counts["junction_declared"]
    assert counts["junction_refused"] > 0
    got = ag.check()
    assert got["marks"]["AC2"] is True


def test_every_quantity_is_typed_exactly_when_its_vector_is_held():
    """AC3: typed_as iff a declared vector; missing ones are named gaps."""
    graph = ag.build()
    typed = {edge["source"] for edge in graph["edges"]
             if edge["kind"] == "typed_as"}
    dimensions = {node["id"] for node in graph["nodes"]
                  if node["kind"] == "dimension"}
    missing = {gap["quantity_id"] for gap in graph["gaps"]
               if gap["kind"] == "missing-dimension"}
    quantities = {node["id"]: node for node in graph["nodes"]
                  if node["kind"] == "quantity"}
    for qid, node in quantities.items():
        assert (qid in typed) == (node["data"]["dimension"] is not None), qid
        if node["data"]["dimension"] is not None:
            assert node["data"]["dimension"] in dimensions
    assert missing == {qid for qid, node in quantities.items()
                       if node["data"]["dimension"] is None}
    # one node per exact vector: equal vectors are one dimension.
    assert len(dimensions) == len({graph_dimension(node) for node in graph["nodes"]
                                   if node["kind"] == "dimension"})
    assert graph["counts"]["typed_as"] > 0
    got = ag.check()
    assert got["marks"]["AC3"] is True


def graph_dimension(node):
    return node["data"]["text"]


def test_the_reading_agrees_with_the_trees_own_identity_classes():
    """AC4: the query answers, and it is not a second source for classes."""
    graph = ag.build()
    table = qg.classes()
    outside = 0
    for node in graph["nodes"]:
        if node["kind"] != "quantity":
            continue
        key = (node["data"]["wheel"], node["data"]["name"])
        record = ag.quantity_record(node["id"], graph)
        expected = table.get(key)
        if expected is None:
            # A table-only quantity has no vertex in the tree's table, so it
            # is a singleton: no declared junction can join it.
            outside += 1
            expected = (key,)
            assert record["joined"] is False
        assert record["identity"] == [f"{w}.{n}" for w, n in expected], node["id"]
    got_counts = ag.check()
    assert got_counts["outside_identity_table"] == outside
    power = ag.quantity_record("W1 power")
    assert power["dimension_text"] == "L^2/1 M^1/1 T^-3/1"
    assert [item["equation"] for item in power["mentions"]] == [
        "power = voltage * current"]
    assert "W15.power" in power["identity"] and power["joined"] is True
    got = ag.check()
    assert got["marks"]["AC4"] is True
    for name in ("power", "energy"):
        try:
            ag.quantity_record(name)
        except ag.QuantityLookupError as exc:
            assert "ambiguous" in str(exc), name


def test_the_tool_reads_the_marks_before_its_figures():
    """The front door: `tools axiom-graph` reads the marks and exits 0."""
    assert tools._axiom_graph(argparse.Namespace(json=False, quantity=None)) == 0
    assert tools._axiom_graph(argparse.Namespace(json=False,
                                                 quantity="W1.power")) == 0
