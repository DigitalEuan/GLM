"""The exact rational two-phase simplex (Phase 299).

The marks are those of ``studies/EXACT_SIMPLEX_STUDY.md`` §2, declared before
the module was written: the declared linear programs, the named refusals,
Beale's cycling program, the zero-sum game, the coupled packing step, the
tool and its English routes, and no float on the path.
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal.reasoning import exact_simplex as xs
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import phrase_tool, run_tool


class TestTheSimplex:
    def test_the_declared_programs_answer_exactly(self):
        for name, text, expected, _point in xs.CONTROLS:
            program, solution = xs.solve_linear_program(text)
            assert solution.value == expected, name
            assert xs._feasible(program, solution.point), name
            assert xs._attains(program, solution.point) == solution.value, name
            assert xs._brute_force_max(program) == expected, name

    def test_an_infeasible_program_is_refused_by_name(self):
        with pytest.raises(xs.SimplexRefusal) as error:
            xs.solve_linear_program("max x; x <= 1; x >= 2")
        assert error.value.cause == "infeasible"
        assert "infeasible" in str(error.value)

    def test_an_unbounded_program_is_refused_by_name(self):
        with pytest.raises(xs.SimplexRefusal) as error:
            xs.solve_linear_program("max x + y; x + y >= 1")
        assert error.value.cause == "unbounded"
        assert "unbounded" in str(error.value)

    def test_a_malformed_program_is_refused(self):
        for text, needle in (
                ("min x; x <= 1", "maximum"),
                ("max x + ; x <= 1", "sign"),
                ("max x; x + y", "exactly one"),
                ("max 1/0 x; x <= 1", "coefficient"),
                ("max x 2; x <= 3", "'+' or '-'")):
            with pytest.raises(ValueError) as error:
                xs.parse_linear_program(text)
            assert needle.lower() in str(error.value).lower(), text

    def test_a_negative_right_hand_side_runs_phase_one(self):
        solution = xs.exact_simplex_max(
            [Fraction(1)], [[Fraction(-1)]], [Fraction(-1)],
            [[Fraction(1)]], [Fraction(3)])
        assert solution.value == Fraction(3)
        assert solution.point == (Fraction(3),)

    def test_a_float_coefficient_is_refused(self):
        with pytest.raises(TypeError):
            xs.exact_simplex_max([1.5], [[Fraction(1)]], [Fraction(2)])

    def test_beales_cycling_program_stops_at_one(self):
        _program, solution = xs.solve_linear_program(xs.BEALE)
        assert solution.value == Fraction(1)
        assert xs._brute_force_max(
            xs.parse_linear_program(xs.BEALE)) == Fraction(1)

    def test_zero_sum_game_has_exact_value_and_strategies(self):
        game = xs.solve_zero_sum_game(xs.GAME)
        assert game["value"] == Fraction(0)
        assert game["column_value"] == Fraction(0)
        assert game["row"] == (Fraction(1, 6), Fraction(1, 2), Fraction(1, 3))
        assert game["column"] == game["row"]
        payoff = [[Fraction(v) for v in row] for row in xs.GAME]
        for j in range(3):
            assert sum((game["row"][i] * payoff[i][j]
                        for i in range(3)), Fraction(0)) >= game["value"]
        for i in range(3):
            assert sum((payoff[i][j] * game["column"][j]
                        for j in range(3)), Fraction(0)) <= game["value"]

    def test_packing_step_reaches_alpha_one_on_both_grids(self):
        rows = xs.packing_controls()
        assert [row["alpha"] for row in rows] == list(xs.PACKING_ALPHAS)
        assert [row["name"] for row in rows] == ["n=5", "n=10"]

    def test_packing_grid_answers_exact_coordinates(self):
        for grid, count in (("5", 5), ("n=10", 10)):
            row = xs.packing_grid(grid)
            assert len(row["coords"]) == count
            assert row["coords"] == xs.PACKING_EXPECTED[row["name"]]
            assert all(isinstance(v, Fraction)
                       for c in row["coords"] for v in c)
            assert xs._packing_valid(row["coords"], row["box"])
        with pytest.raises(ValueError):
            xs.packing_grid("7")

    def test_no_float_site_in_the_module(self):
        assert exactness.module_float_sites(Path(xs.__file__)) == {}
        assert [hit for hit in exactness.certain_float_divisions()
                if hit[0].endswith("reasoning/exact_simplex.py")] == []


class TestTheTool:
    def test_the_router_answers_a_linear_program(self):
        result = run_tool("tool simplex max 3x + 2y; 2x + y <= 4; x + 2y <= 5")
        assert result.ok
        assert result.figures["value"] == "7"
        assert "x=1" in result.text and "y=2" in result.text
        assert "exact" in result.text

    def test_the_router_answers_an_equality_program(self):
        result = run_tool("tool simplex max x + y; x + 2y = 5; x <= 3; y <= 2")
        assert result.ok
        assert result.figures["value"] == "4"

    def test_the_router_answers_a_zero_sum_game(self):
        result = run_tool("tool simplex game 0,-2,3; 2,0,-1; -3,1,0")
        assert result.ok
        assert result.figures["value"] == "0"
        assert result.figures["row"] == ["1/6", "1/2", "1/3"]
        assert "row player" in result.text

    def test_the_router_refuses_a_malformed_program(self):
        result = run_tool("tool simplex min x; x <= 1")
        assert not result.ok
        assert "refused" in result.text
        assert "max" in result.text

    def test_the_router_refuses_an_unbounded_program(self):
        result = run_tool("tool simplex max x + y; x + y >= 1")
        assert not result.ok
        assert "unbounded" in result.text

    def test_the_sentence_router_reaches_the_tool(self):
        assert phrase_tool("solve the linear program max 3x + 2y; 2x + y <= 4") \
            == "tool simplex max 3x + 2y; 2x + y <= 4"
        assert phrase_tool("solve zero-sum game 0,-2,3; 2,0,-1; -3,1,0") \
            == "tool simplex game 0,-2,3; 2,0,-1; -3,1,0"
        assert phrase_tool("maximize the LP x; x <= 1") \
            == "tool simplex max x; x <= 1"
        assert phrase_tool("maximize the LP max x; x <= 1") \
            == "tool simplex max x; x <= 1"
        assert run_tool(phrase_tool("maximize the LP x; x <= 1")) \
            .figures["value"] == "1"

    def test_the_router_answers_the_packing_coordinates(self):
        for grid, count in (("5", 5), ("10", 10)):
            result = run_tool(f"tool simplex packing {grid}")
            assert result.ok
            assert result.figures["grid"] == f"n={grid}"
            assert result.figures["alpha"] == "1"
            assert result.figures["steps"] == 1
            coords = result.figures["coords"]
            assert len(coords) == count
            expected = [[str(v) for v in c]
                        for c in xs.PACKING_EXPECTED[f"n={grid}"]]
            assert coords == expected
            assert all("." not in v for c in coords for v in c)
            assert all(v in result.text for c in coords for v in c)
            assert "(x, y, cos, sin)" in result.text
            assert "181/256 for sqrt(2)/2" in result.text
        both = run_tool("tool simplex packing")
        assert both.ok
        assert [g["grid"] for g in both.figures["grids"]] == ["n=5", "n=10"]
        for got in both.figures["grids"]:
            expected = [[str(v) for v in c]
                        for c in xs.PACKING_EXPECTED[got["grid"]]]
            assert got["coords"] == expected

    def test_the_router_refuses_an_unknown_packing_grid(self):
        result = run_tool("tool simplex packing 7")
        assert not result.ok
        assert "5 or 10" in result.text

    def test_the_sentence_router_reaches_the_packing_step(self):
        for text, grid in (("run the packing step on the n=5 grid", "5"),
                           ("solve the coupled packing step for 10", "10")):
            phrase = phrase_tool(text)
            assert phrase == f"tool simplex packing {grid}"
            result = run_tool(phrase)
            assert result.ok
            assert result.figures["grid"] == f"n={grid}"
            assert result.figures["coords"] == [
                [str(v) for v in c]
                for c in xs.PACKING_EXPECTED[f"n={grid}"]]

    def test_the_report_holds_all_eight_marks(self):
        report = xs.simplex_report()
        assert report["holds"], [m for m in report["marks"] if not m["holds"]]
        assert report["held"] == 8
        assert report["beale"] == "1"
        assert report["packing"] == {"n=5": "1", "n=10": "1"}
