"""Tests for the layer theorem read over the package's frame operators.

*Created 7 December 2026.*

``studies/PI_PHI_E_DEEPDIVE_RESULTS_STUDY.md`` declared the marks (§3) before
this module existed; these tests pin what §9 quotes:

* the **matrix** of a declared member is the package's own operator, built by
  ``frame_operators.apply`` on the two basis vectors;
* the **order** of every declared member is decided exactly, and every
  finite-order member's character value is an integer;
* **π and e** are refused on every declared member, with the coordinate that
  decides it, and **φ** is refused there too -- but admitted at the rotation of
  order ten, where ζ¹⁰ = 1 and ζ + ζ⁻¹ satisfies ``y² - y - 1 = 0``;
* the **control** (the same operator with the layer constraint removed)
  attaches the value and gives no reading;
* the **surface before the constraint** -- ``tool frame`` without the layer
  question -- cannot answer the question at all;
* the **tool** answers over the router, and an undeclared family is refused.
"""

from __future__ import annotations

from fractions import Fraction as F

from glm_universal.reasoning import frame_layers as fl
from glm_universal.reasoning import frame_operators as fo
from glm_universal.runtime import toolbox


def test_the_matrix_of_a_member_is_the_packages_own_operator():
    # u = 1/2 is the Doppler factor 3, the worked boost of the source document
    m = fl.matrix("boost", {"k": F(3)})
    assert m == ((F(5, 3), F(-4, 3)), (F(-4, 3), F(5, 3)))
    for family, params in (("boost", {"k": F(3)}),
                           ("rotation", {"w": (F(3, 5), F(4, 5))}),
                           ("units", {"s": F(2)}),
                           ("boost_units", {"alpha": F(2), "beta": F(3)}),
                           ("rotation_units", {"w": (F(2), F(-1))})):
        mat = fl.matrix(family, params)
        for q in ((F(7), F(3)), (F(1), F(0)), (F(2), F(-1))):
            acted = (mat[0][0] * q[0] + mat[0][1] * q[1],
                     mat[1][0] * q[0] + mat[1][1] * q[1])
            assert acted == fo.apply(family, params, q)


def test_every_declared_family_is_read():
    r = fl.check()
    assert set(r["families"]) == set(fo.FAMILIES)
    assert r["members"] == 23


def test_the_order_is_decided_exactly():
    finite = {
        ("identity", ()): 1,
        ("swap", ()): 2,
        ("parity", ()): 2,
        ("units", ("s", F(1))): 1,
        ("boost", ("k", F(1))): 1,
        ("rotation", ("w", (F(1), F(0)))): 1,
        ("rotation", ("w", (F(-1), F(0)))): 2,
        ("rotation", ("w", (F(0), F(1)))): 4,
        ("rotation", ("w", (F(0), F(-1)))): 4,
        ("boost_units", ("alpha", F(1), "beta", F(1))): 1,
        ("rotation_units", ("w", (F(1), F(0)))): 1,
    }
    got = {}
    for family, params in fl.MEMBERS:
        key = (family, tuple(v for name in fl.PARAM_NAMES[family]
                             for v in (name, params[name])))
        got[key] = fl.order(fl.matrix(family, dict(params)))[0]
    for key, k in finite.items():
        assert got[key] == k, (key, got[key])
    # parameters off the rational circle, and a change of units, are infinite:
    for family, params in (("units", {"s": F(3)}),
                           ("boost", {"k": F(3)}),
                           ("rotation", {"w": (F(3, 5), F(4, 5))}),
                           ("rotation_units", {"w": (F(2), F(0))}),
                           ("boost_units", {"alpha": F(3), "beta": F(4)})):
        assert fl.order(fl.matrix(family, params))[0] is None, (family, params)


def test_every_finite_order_character_is_an_integer():
    r = fl.check()
    assert r["non_integer_characters"] == []
    assert r["finite_order"] == len(r["finite_order_characters"]) == 11
    assert r["orders"] == [1, 2, 4]
    for name, trace in r["finite_order_characters"].items():
        assert F(trace).denominator == 1, (name, trace)


def test_pi_and_e_are_refused_on_every_declared_member():
    r = fl.check()
    assert r["rational_characters"] == r["members"] == 23
    assert r["pi_refused"] == r["e_refused"] == r["phi_refused"] == 23
    for family, params in fl.MEMBERS:
        c = fl.control(fl.member_text(family, dict(params)), "pi")
        assert c["reading"] is None and c["attached"] is True


def test_phi_is_admitted_by_the_rotation_of_order_ten():
    r = fl.check()
    phi = r["phi"]
    assert phi["zeta_tenth_root"] and phi["smaller_power"] == 10
    assert phi["order"] == 10
    assert phi["zeta_fifth_power_is_minus_one"] is True
    assert phi["phi_satisfies_x2_minus_x_minus_1"] is True
    assert phi["phi_is_trace_of_order_ten"] is True
    assert r["order_ten_admits_phi"] is True
    ok, text, figures = fl.layer_text("order-ten ? phi")
    assert ok and figures["status"] == "admitted"
    assert figures["order"] == 10
    assert "y² - y - 1 = 0" in text
    assert "the control" in text


def test_the_order_ten_rotation_refuses_pi_and_e():
    for value in ("pi", "e"):
        ok, text, figures = fl.layer_text(f"order-ten ? {value}")
        assert not ok and figures["status"] == "refused"
        assert "ζ + ζ⁻¹" in text and "algebraic" in text
        assert figures["control"]["reading"] is None


def test_phi_is_refused_by_a_rational_parameter_member():
    ok, text, figures = fl.layer_text("rotation w=0,1 ? phi")
    assert not ok and figures["status"] == "refused"
    assert figures["trace"] == "0" and figures["order"] == 4
    assert "order-ten ? phi" in text   # it says where φ does enter


def test_the_wrong_layer_is_refused_with_its_coordinate():
    ok, text, figures = fl.layer_text("identity ? pi")
    assert not ok and figures["status"] == "refused"
    assert figures["trace"] == "2" and figures["order"] == 1
    assert "trace 2" in text and "rational while π is not" in text


def test_no_lattice_symmetry_carries_pi_or_e():
    for value in ("pi", "e", "phi"):
        ok, text, figures = fl.layer_text(f"lattice trace=5 ? {value}")
        assert not ok and figures["status"] == "refused"
        assert "character value is an integer" in text


def test_the_control_attaches_the_value_and_gives_no_reading():
    c = fl.control("identity", "pi")
    assert c["status"] == "unconstrained" and c["attached"] is True
    assert c["reading"] is None
    for query in ("identity ? pi", "boost k=3 ? e", "order-ten ? phi",
                  "rotation w=3/5,4/5 ? phi"):
        _ok, text, _figures = fl.layer_text(query)
        assert "with the layer constraint removed" in text
        assert "gives no reading" in text


def test_the_frame_surface_before_the_constraint_cannot_answer():
    # the question asked of the surface as it stood before this round
    ok, text, _figures = fo.frame_text("1,0 -> 1,0 ? pi")
    assert not ok
    assert text.startswith("refused: tool frame")   # it has no layer question


def test_an_undeclared_family_and_an_unknown_value_are_refused():
    ok, text, _ = fl.layer_text("widget ? pi")
    assert not ok and "is not a declared family" in text
    ok, text, _ = fl.layer_text("identity ? tau")
    assert not ok and "is not a value the layer question names" in text
    ok, text, _ = fl.layer_text("identity")
    assert not ok and "tool layer FAMILY" in text


def test_the_tool_answers_over_the_router():
    got = toolbox.run_tool("tool layer order-ten ? phi")
    assert got.ok, got.text
    assert "admitted" in got.text and "φ" in got.text
    got = toolbox.run_tool("tool layer identity ? pi")
    assert not got.ok
    assert "refused" in got.text and "trace 2" in got.text
