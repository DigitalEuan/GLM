"""Tests for colour induction: ``tool induce`` on colour grids whose shape may
change, and ``tool arc`` on the stored ARC tasks (Phase 178, part A).

*Created 22 October 2026 (Phase 178).*

*Last altered 30 December 2026 (Phase 506: one test added for the measurement of `COLOUR_INDUCTION_STUDY.md` §29 -- `CANDIDATE_SHIFT` (`shift_right`) and `CANDIDATE_CARRY` (`carry_right`) exported and not in `FITTED` (10 families), operators 35 and chain steps 11; the direct rule, fit and mismatch controls; the fixed rows `translate_right` 2000 and 2007, `extend_right` 2000 and `enclosed_fill` 2017; the stored `outside_candidates` block (shift in vocabulary 1,188/0/162 and outside 89/0/361 with 89 changed rows; carry in vocabulary 1,187/0/163 and outside 90/0/360 with 91 changed rows, the one lost in-vocabulary row `enclosed_fill` 2/17; both ARC 10/0/40, nothing shipped, old blocks unchanged)).*

*Last altered 24 December 2026 (Phase 505: one test added for the shipping decision of `COLOUR_INDUCTION_STUDY.md` §28 -- `governed_shipping` exported and stored, both `half_logic_zero` and `readable_fitted_probe` shipped (`FITTED` 10, `FITTED_LEGACY` 9), the shipped solver 1,188 right, 0 wrong, 162 refused, the full shipped ask 1,350 right, 0 wrong, 0 refused, 164 asks and outside 0 right, 0 wrong, 450 refused, 91 asks, the fixed controls, the old blocks unchanged at legacy controls, and report marks 11 of 12 with only L missed; the live shipped pins move to 10 families and 1,188 right, 162 refused).*

*Last altered 24 December 2026 (Phase 504: one test added for the governed refusal measurement of `COLOUR_INDUCTION_STUDY.md` §27 -- `CANDIDATE_HALF` (`half_logic_zero`) and the readable fitted probe helpers exported, their split, fit, unread and control behaviour, the 20 governed refusals (15 `untested`, 5 `unsolved`), the candidate-only 5 right, probe-only 15 right in 15 asks and combined 20 right in 15 asks with 0 wrong, and the stored `governed_refusals` block with its controls and unchanged shipped blocks).*

*Last altered 24 December 2026 (Phase 503: one test added for the shipping decision of `COLOUR_INDUCTION_STUDY.md` §26 -- `shipping_decision` exported and stored, the seven measured candidates decided (the count-probe ordering shipped, the other six not shipped), the shipped ask tallies 147 right, 0 wrong, 0 refused, 149 asks against legacy 137 right, 10 refused, 151 asks, the fixed-task controls, the 1,080-query subset 122 right in 122 asks against legacy 123 asks, cost bound 26/78, and the stored lower blocks unchanged; the old Phase 502 member test now passes `count_probes=False` for the legacy control).*

*Last altered 23 December 2026 (Phase 500: one test added for the
 demonstration-invariant refutation of `COLOUR_INDUCTION_STUDY.md` §23 --
 `invariant_breaks` and `refute_by_invariant` in `__all__`, the shape,
 counts, new-colour and untested-invariant controls, the `complete_h` 3/17
 `local_rule_small` refutation without an ask, the `enclosed_fill` 2/4
 no-break control, and the stored `invariant_refute` block: not shipped,
 11 queries and 17 survivors refuted, in-vocabulary tally unchanged at
 1,183 right, 0 wrong, 167 refused, 1 wrong outside, 9 changed, 10
 accidental-invariant rows, ARC 10 right of 50).*

*Last altered 23 December 2026 (Phase 499: one test added for the readable
 frame probe of `COLOUR_INDUCTION_STUDY.md` §22 -- the readable frame pool,
 the choice and the loop, the three `enclosed_fill` controls answered right in
 1 ask each instead of 5 separating asks, the `max_asks=0` and no-output
 controls, and the stored `frame_ask` block: 7 of 7 right, 0 wrong, 29 asks).*

*Last altered 23 December 2026 (Phase 498: one test added for the structured
 local-rule class `local_rule_small` of `COLOUR_INDUCTION_STUDY.md` §21 -- 9
 fitted families, 35 operators, 11 chain steps, 728 rules in four shapes, the
 5x5 shadow control and its unread, span-rule and fit-refusal controls, and
 the stored `local_rule_small` block with its own fits and synthetic reading).*

*Last altered 23 December 2026 (Phase 497: one test added for what the 7
 still-refused candidate-unread synthetic queries need (`COLOUR_INDUCTION_STUDY.md`
 §20) -- the live 6-ask, shipped-ask and 5-separating-ask continuations, and
 the stored `local_rule_ask_needs` block: 7 of 7 right, 0 wrong, 0 refused,
 41 asks).*

*Last altered 23 December 2026 (Phase 496: one test added for the
 local-neighbourhood ask of `COLOUR_INDUCTION_STUDY.md` §19 -- the probe
 pool and choice, the 5x5 shadow control answered right in 2 asks with 0
 wrong, the max-asks-0 and no-output controls, the empty pool when the
 candidate does not fit, the 16-grid pool on `396d80d7` and the stored
 `local_rule_ask` block).*

*Last altered 23 December 2026 (Phase 495: one test added for the local-rule
 candidate `local_rule_3x3` of `COLOUR_INDUCTION_STUDY.md` §18 -- 9 fitted
 families, 35 operators, 11 chain steps, the 5x5 shadow control with its
 span-rule and unread controls, the non-background-change refusal, the one
 stored task it fits (`396d80d7`), and its measured, not shipped, figures).*

*Last altered 23 December 2026 (Phase 494: one test added for the line-drawing
 operator `lines_to_hub` of `COLOUR_INDUCTION_STUDY.md` §17 -- 35 operators,
 11 chain steps, no two-step composition, the hub-line control, the no-hub,
 two-hub and crossing refusals, and the stored task `d43fd935` answered right
 by `lines_to_hub`).*

*Last altered 23 December 2026 (Phase 493: one test added for the per-object
 operator `lift_objects` of `COLOUR_INDUCTION_STUDY.md` §16 -- 34 operators,
 11 chain steps, no two-step composition, the up-by-height control, the
 top-edge and overlap refusals, and the stored task `5521c0d9` answered
 right by `lift_objects`).*

*Last altered 23 December 2026 (Phase 492: two tests added for the bounded
 chain ladder and the fresh in-vocabulary families `chain3` and `chain4` of
 `COLOUR_INDUCTION_STUDY.md` §15 -- the 11 step operators, the three-step and
 four-step controls, the lower-tier control, the truncation bound and the
 invariant skip, and the two fresh rules and family counts).*

*Last altered 23 December 2026 (Phase 491: one test added for the fresh
 out-of-vocabulary family `recolour_by_exact_size` of
 `COLOUR_INDUCTION_STUDY.md` §14 -- the rule recolours objects by exact cell
 count, the shipped gate refuses every query as untested, and the solver
 without the span rule answers wrong; the out-of-vocabulary set is now 5
 families).*

*Last altered 23 December 2026 (Phase 490: one test added for the moved
 `count_bar` in-vocabulary family and the fresh out-of-vocabulary
 `diagonal_line` family of `COLOUR_INDUCTION_STUDY.md` §13).*

*Last altered 23 December 2026 (Phase 489: one test added for
 `bar_of_objects` in `COLOUR_INDUCTION_STUDY.md` §12 -- it counts 4-connected
 objects, refuses empty and two-colour grids, keeps `bar_of_cells` on adjacent
 cells, and turns the ambiguous count query into a refusal).*

*Last altered 23 December 2026 (Phase 488: three tests added for the widened
 vocabulary of `COLOUR_INDUCTION_STUDY.md` §11 -- `tile_turn` with its
 non-square refusal and its stored task, `swap_in_objects` with its one-colour
 and three-colour refusals and its stored task, and `enclosed_fill_by_size`
 with its unseen-size refusal, one-colour default and stored task).*

*Last altered 23 December 2026 (Phase 481: three tests added for the widened
 vocabulary of `COLOUR_INDUCTION_STUDY.md` §10 -- the row-marker fitted family
 with its unseen-column refusal, the single-colour bar with its two-colour
 refusal, and the three new ARC answers with the five-task tally).*

*Last altered 16 December 2026 (Phase 312: the tool result comparison includes
 the explicit `source` and `lean_files` labels of `run_tool` while keeping the
 payload equality with `pipeline_kit.induce_text`).*

*Reconstructed 31 October 2026 (repository check): the original was lost in
the October 2026 reorganisation; rebuilt from ``tests/README.md``'s row for
this file (ten tests), ``MASTER_PLAN.md`` Phase 178 and the reconstructed
``reasoning/colour_induction.py`` and ``reasoning/colour_induction_study.py``.
The tasks below are this reconstruction's.*

``studies/COLOUR_INDUCTION_STUDY.md`` declared the marks. These tests pin:

* the **Lean file** ``ColourInduction.lean`` states its recorded theorems
  with no ``sorry``; while it is lost (October 2026 reorganisation) it must
  be recorded in ``studies/_lean_files_needed.md`` and the study's mark L
  must report it not met (the pattern of ``test_lorentzian_majority.py``);
* **grids** are parsed and one **background** read per task;
* the **invariant reading** skips the count-keeping operators when a
  demonstration changes the colour counts, and skipping changes no verdict;
* the **span rule**: one demonstration of a recolour is not answered (no fit
  was tested on a demonstration it was not fitted to), two are;
* a **symmetry** is answered, and a query showing a colour no demonstration
  showed is refused (the unread rule);
* a **shape-changing** tile is answered;
* ``tool induce`` sends colour tasks to the colour solver and binary tasks to
  the pipeline kit exactly as before;
* ``tool arc`` reads a stored task and grades its answer;
* the **English openings** reach ``tool arc`` and ``tool induce``;
* the **stored measurement**, when current, meets C1, C5, C6, R1, B and T
  (the reconstruction's take misses C3, C4, R2, R3 and L; Phase 178's take
  missed C2, C4, R2 and R3).
"""

from __future__ import annotations
_BAR9 = "990000/000000/000000/000000/000000/000000/000000"
_READING = "000000/090000/900000/000099/999099/000000"

from glm_universal.constants import LEAN_FILES_NEEDED, lean_file
from glm_universal.lean_check import audited_or_held
from glm_universal.reasoning import colour_induction as ci
from glm_universal.reasoning import colour_induction_study as cis
from glm_universal.reasoning import pipeline_kit as pk
from glm_universal.runtime.toolbox import phrase_tool, run_tool

_RECOLOUR = "120/300 -> 340/500 ; 210/003 -> 430/005 ? 210/030"
_BINARY = "10/00 -> 01/00 ; 00/10 -> 00/01 ? 10/10"


def _solve(arg, **kw):
    pairs, query, why = ci.parse_task(arg)
    assert pairs is not None, why
    return ci.solve(pairs, query, **kw)


def test_lean_file_states_the_theorems_without_sorry():
    path = lean_file(ci.LEAN_FILE)   # build tree, or awaiting_recovery/
    if not path.exists():
        # lost in the October 2026 reorganisation: it must then be recorded
        # as missing, and the study's Lean mark must say so.
        assert "`ColourInduction.lean`" in LEAN_FILES_NEEDED.read_text(
            encoding="utf-8")
        lean = cis._lean()
        assert lean["present"] is False and lean["theorems"] == 0
        return
    text = path.read_text(encoding="utf-8")
    assert audited_or_held("RequestProject.GLM.ColourInduction")
    for name in ci.LEAN_THEOREMS:
        assert f"theorem {name}" in text, name
    assert "sorry" not in text


def test_grids_parsed_and_the_background_read():
    assert ci.parse_grid("120/300") == ((1, 2, 0), (3, 0, 0))
    assert ci.parse_grid("1 2/3 4") == ((1, 2), (3, 4))
    assert ci.parse_grid("1,2/3,4") == ((1, 2), (3, 4))
    assert ci.parse_grid("12/3") is None          # not rectangular
    assert ci.parse_grid("1a/34") is None         # not colours 0-9
    pairs, query, why = ci.parse_task(_RECOLOUR)
    assert why == "" and len(pairs) == 2 and query == ((2, 1, 0), (0, 3, 0))
    assert ci.background(pairs, query) == 0
    # a tie goes to the smaller colour
    g = ((1, 2), (2, 1))
    assert ci.background([(g, g)]) == 1
    assert ci.parse_task("120/300 -> 340/500")[0] is None     # no query
    assert ci.is_colour_task(pairs, query)
    bp, bq, _ = ci.parse_task(_BINARY)
    assert not ci.is_colour_task(bp, bq)


def test_invariant_reading_skips_count_keeping_operators():
    arg = ("123/400 -> 112233/112233/440000/440000 ; "
           "05/67 -> 0055/0055/6677/6677 ? 89/10")
    pairs, query, _ = ci.parse_task(arg)
    inv = ci.read_invariants(pairs)
    assert inv == {"counts_kept": False, "no_new_colour": True,
                   "shape_kept": False}
    reading = ci.read_task(pairs, query)
    assert reading["skipped_by_invariant"] > 0
    keepers = {o.name for o in ci.operators() if o.count_keep}
    assert "flip_h" in keepers and "rotate90" in keepers
    assert not keepers & {s.name for s in reading["survivors"]}
    with_it = ci.verdict(reading)
    without = ci.verdict(ci.read_task(pairs, query, invariant=False))
    assert without["skipped_by_invariant"] == 0
    assert without["tried"] > with_it["tried"]
    assert with_it["status"] == without["status"] == "answered"
    assert ci.grid_text(with_it["answer"]) == "8899/8899/1100/1100"
    assert with_it["answer"] == without["answer"]


def test_one_demonstration_of_a_recolour_is_not_answered():
    one = _RECOLOUR.split(";")[0] + " ? 210/030"
    r = _solve(one)
    assert r["status"] == "untested" and r["answer"] is None
    assert "colour_map" in r["survivors"]
    # counted as tested by its own fit, the same family would answer
    assert _solve(one, span_rule=False)["status"] == "answered"
    # a second demonstration tests it, and it answers
    r2 = _solve(_RECOLOUR)
    assert r2["status"] == "answered"
    assert ci.grid_text(r2["answer"]) == "430/050"
    assert "colour_map" in r2["tested"]


def test_a_symmetry_answered_and_unread_colours_refused():
    r = _solve("120/034/500 -> 021/430/005 ; 006/780/090 -> 600/087/090 "
               "? 300/045/600")
    assert r["status"] == "answered"
    assert ci.grid_text(r["answer"]) == "003/540/006"
    assert "flip_h" in r["survivors"]
    # colour 7 is in no demonstration: the colour map never read it
    u = _solve("120/300 -> 340/500 ; 210/003 -> 430/005 ? 710/030")
    assert u["status"] == "unread" and u["answer"] is None
    assert u["unread"]["colour_map"] == ["colour 7"]
    ok, text, fig = ci.induce_colour_text(*ci.parse_task(
        "120/300 -> 340/500 ; 210/003 -> 430/005 ? 710/030")[:2])
    assert not ok and fig["status"] == "unread"
    assert "unread_fitted_refuses" in text


def test_a_shape_changing_tile():
    r = _solve("123/400 -> 123123/400400/123123/400400 ; "
               "05/67 -> 0505/6767/0505/6767 ? 89/10")
    assert r["status"] == "answered"
    assert ci.grid_text(r["answer"]) == "8989/1010/8989/1010"
    assert "tile2x2" in r["survivors"]


def test_tool_induce_routes_colour_and_binary_tasks():
    t = run_tool(f"tool induce {_RECOLOUR}")
    assert t.ok and t.figures.get("solver") == "colour"
    assert t.figures.get("answer") == "430/050"
    assert ci.induce_tool_text(_RECOLOUR)[2]["solver"] == "colour"
    # a binary task whose grids keep their shape: the pipeline kit, unchanged
    want = pk.induce_text(_BINARY)
    b = run_tool(f"tool induce {_BINARY}")
    assert (b.ok, b.text) == want[:2]
    assert {k: v for k, v in b.figures.items()
            if k not in ("source", "lean_files")} == want[2]
    assert b.figures.get("source") in {"lean", "python"}
    assert isinstance(b.figures.get("lean_files"), list)
    assert ci.induce_tool_text(_BINARY) == want
    assert b.figures.get("solver") != "colour"


def test_row_marker_family_answers_and_refuses_unseen_column():
    r = _solve("10/01 -> 22/33 ; 01/10 -> 33/22 ? 10/01")
    assert r["status"] == "answered"
    assert ci.grid_text(r["answer"]) == "22/33"
    assert r["survivors"] == ["row_marker_colour"]
    assert r["tested"] == ["row_marker_colour"]
    u = _solve("10/01 -> 22/33 ; 01/10 -> 33/22 ? 001/100")
    assert u["status"] == "unread" and u["answer"] is None
    assert u["unread"] == {"row_marker_colour": ["marker column 2"]}
    m = _solve("10/01 -> 22/33 ; 01/10 -> 33/22 ? 11/10")
    assert m["status"] == "unread" and m["answer"] is None
    assert m["unread"] == {"row_marker_colour": ["one marker in every row"]}


def test_bar_of_cells_answers_one_colour_and_refuses_two():
    # the operator: one non-background colour gives a bar of its count
    assert ci.bar_of_cells(((2, 0, 0), (2, 0, 0)), 0) == ((2, 2),)
    assert ci.bar_of_cells(((0, 2, 0), (0, 0, 2)), 0) == ((2, 2),)
    # negative: no non-background cell, and two non-background colours
    assert ci.bar_of_cells(((0, 0), (0, 0)), 0) is None
    assert ci.bar_of_cells(((2, 3, 0), (2, 0, 0)), 0) is None
    # negative on the gate: two demos of two colour-2 cells, two cells apart,
    # and a query with two non-background colours is not answered
    pairs = [(((2, 0, 0), (0, 2, 0)), ((2, 2),)),
             (((0, 2, 0), (2, 0, 0)), ((2, 2),))]
    r = ci.solve(pairs, ((2, 3, 0), (0, 0, 0)))
    assert r["status"] == "ambiguous" and r["answer"] is None
    # positive control on the declared stored task
    ok, _text, fig = ci.arc_text("d631b094")
    assert ok and fig["right"] == fig["tests"] and fig["wrong"] == 0
    task = ci.arc_task("d631b094")
    pairs = [(ci._g(p["input"]), ci._g(p["output"]))
             for p in task["train"]]
    r = ci.solve(pairs, ci._g(task["test"][0]["input"]))
    assert r["status"] == "answered" and "bar_of_cells" in r["survivors"]


def test_bar_of_objects_counts_objects_and_keeps_cells():
    # the operator: one non-background colour gives a bar of its 4-connected
    # object count; bar_of_cells keeps the cell count
    assert ci.bar_of_objects(((2, 0, 0), (2, 0, 0)), 0) == ((2,),)
    assert ci.bar_of_objects(((0, 2, 0), (0, 0, 2)), 0) == ((2, 2),)
    assert ci.bar_of_cells(((2, 0, 0), (2, 0, 0)), 0) == ((2, 2),)
    assert ci.bar_of_objects(((0, 0), (0, 0)), 0) is None
    assert ci.bar_of_objects(((2, 3, 0), (2, 0, 0)), 0) is None
    # isolated-cell demonstrations do not settle cells against objects on a
    # query with adjacent cells: it refuses instead of giving a wrong bar
    pairs = [(((2, 0, 0), (0, 2, 0)), ((2, 2),)),
             (((0, 2, 0), (2, 0, 0)), ((2, 2),))]
    r = ci.solve(pairs, ((2, 0, 0), (2, 0, 0)))
    assert r["status"] == "ambiguous" and r["answer"] is None
    # adjacent-cell demonstrations settle it on the object count
    pairs = [(((2, 0, 0), (2, 0, 0)), ((2,),)),
             (((0, 2, 0), (0, 0, 2)), ((2, 2),))]
    r = ci.solve(pairs, ((0, 2, 0), (0, 2, 0)))
    assert r["status"] == "answered" and r["answer"] == ((2,),)


def test_count_bar_inside_and_diagonal_line_outside():
    assert "count_bar" in cis.IN_VOCAB and "count_bar" not in cis.OUT_VOCAB
    assert "diagonal_line" in cis.OUT_VOCAB
    assert "diagonal_line" not in cis.IN_VOCAB
    assert len(cis.IN_VOCAB) == 15 and len(cis.OUT_VOCAB) == 5
    pairs, (query, truth) = cis.task("diagonal_line", 7, 2)
    for x, y in pairs + [(query, truth)]:
        assert (len(y), len(y[0])) == (len(x), len(x[0]))
        cols = {v for row in x for v in row if v != 0}
        assert len(cols) == 1
        colour = next(iter(cols))
        for r in range(len(x)):
            for c in range(len(x[0])):
                assert y[r][c] == (colour if r == c else 0)
    r = ci.solve(pairs, query)
    assert r["status"] != "answered" and r["answer"] is None


def test_recolour_by_exact_size_exercises_the_span_rule():
    # the family is outside the vocabulary and the set is 13 and 5 families
    assert "recolour_by_exact_size" in cis.OUT_VOCAB
    assert "recolour_by_exact_size" not in cis.IN_VOCAB
    assert len(cis.OUT_VOCAB) == 5
    # the declared rule: objects recoloured by exact cell count
    pairs, (query, truth) = cis.task("recolour_by_exact_size", 2000, 2)
    sizes = {4: 1, 5: 2, 6: 3, 7: 4}
    for x, y in pairs + [(query, truth)]:
        assert (len(y), len(y[0])) == (len(x), len(x[0]))
        for colour, cells in ci.components(x, 0):
            want = sizes.get(len(cells), colour)
            assert all(y[r][c] == want for r, c in cells)
    # shipped refuses as untested; without the span rule the same query is
    # answered wrong; the reading without the invariant matches the shipped one
    for d in cis.DEMOS:
        for q in range(2):
            pairs, (qx, qy) = cis.task("recolour_by_exact_size",
                                       q + 1000 * d, d)
            r = ci.read_task(pairs, qx)
            sh = ci.verdict(r)
            assert sh["status"] == "untested" and sh["answer"] is None
            ns = ci.verdict(r, span_rule=False)
            assert ns["status"] == "answered" and ns["answer"] != qy
            plain = ci.verdict(ci.read_task(pairs, qx, invariant=False))
            assert (plain["status"], plain.get("answer")) == \
                (sh["status"], sh.get("answer"))


def test_chain_ladder_answers_three_and_four_steps_with_a_bound():
    assert ci.CHAIN_MIN_STEPS == 3 and ci.CHAIN_MAX_STEPS == 4
    assert ci.CHAIN_STEP_BOUND == 64
    steps = ci.chain_steps()
    assert len(steps) == 11
    assert {o.name for o in steps} == {
        "rotate90", "rotate180", "rotate270", "flip_h", "flip_v",
        "transpose", "antitranspose", "gravity_down", "gravity_up",
        "gravity_left", "gravity_right"}
    assert all(o.count_keep for o in steps)
    for fam, demos in (("chain3", 2), ("chain4", 3)):
        pairs, (qx, qy) = cis.task(fam, 2000, demos)
        reading = ci.read_task(pairs, qx)
        r = ci.verdict(reading)
        ch = reading["chain"]
        assert r["status"] == "answered" and r["answer"] == qy
        assert ch["ran"] is True and ch["lower_status"] == "unsolved"
        assert ch["bounded"] is False and ch["tried"] > 0
        assert 0 < ch["max_states"] <= ci.CHAIN_STEP_BOUND
        assert ch["chains"] and r["tested"]
    # a lower-tier survivor keeps the chain tier off
    pairs, (qx, qy) = cis.task("flip_h", 2000, 2)
    reading = ci.read_task(pairs, qx)
    assert ci.verdict(reading)["status"] == "answered"
    assert reading["chain"] == {"ran": False}
    # a bound of one state truncates and refuses without a chain survivor
    pairs, (qx, qy) = cis.task("chain3", 2000, 2)
    reading = ci.read_task(pairs, qx)
    cut = ci._chain_reading(pairs, qx, reading["background"],
                            reading["invariants"], bound=1)
    assert cut["bounded"] is True and cut["survivors"] == []
    assert cut["chains"] == [] and cut["tried"] > 0
    # the invariant reading skips the whole tier when counts change
    inv = {"counts_kept": False, "no_new_colour": True, "shape_kept": True}
    skip = ci._chain_reading(pairs, qx, reading["background"], inv)
    assert skip["skipped"] == 1 and skip["tried"] == 0
    assert skip["survivors"] == []


def test_chain_families_rules_and_counts():
    assert "chain3" in cis.IN_VOCAB and "chain4" in cis.IN_VOCAB
    assert "chain3" not in cis.OUT_VOCAB and "chain4" not in cis.OUT_VOCAB
    assert len(cis.IN_VOCAB) == 15 and len(cis.OUT_VOCAB) == 5

    def three(g):
        return tuple(tuple(reversed(r))
                     for r in ci.gravity(ci.gravity(g, 0, "left"), 0, "down"))

    for fam, rule in (("chain3", three),
                      ("chain4", lambda g: ci._transpose(three(g)))):
        for d in cis.DEMOS:
            pairs, (qx, qy) = cis.task(fam, 2000, d)
            for x, y in pairs + [(qx, qy)]:
                assert y == rule(x)
                assert ci._colours(y) == ci._colours(x)
            if d == 2:
                r = ci.solve(pairs, qx)
                assert r["status"] == "answered" and r["answer"] == qy


def test_scale_by_distinct_and_new_arc_answers():
    # the operator: scale each cell by the count of distinct non-background
    # colours; no non-background cell gives no output
    assert ci.scale_by_distinct(((1, 2, 3), (0, 0, 0)), 0) == (
        (1, 1, 1, 2, 2, 2, 3, 3, 3),
        (1, 1, 1, 2, 2, 2, 3, 3, 3),
        (1, 1, 1, 2, 2, 2, 3, 3, 3),
        (0, 0, 0, 0, 0, 0, 0, 0, 0),
        (0, 0, 0, 0, 0, 0, 0, 0, 0),
        (0, 0, 0, 0, 0, 0, 0, 0, 0))
    assert ci.scale_by_distinct(((0, 0), (0, 0)), 0) is None
    assert ci.scale_by_distinct(((1, 0), (1, 0)), 0) == ((1, 0), (1, 0))
    for name, family in (("a85d4709", "row_marker_colour"),
                         ("b91ae062", "scale_by_distinct"),
                         ("d631b094", "bar_of_cells")):
        ok, _text, fig = ci.arc_text(name)
        assert ok and fig["right"] == fig["tests"] and fig["wrong"] == 0
        task = ci.arc_task(name)
        pairs = [(ci._g(p["input"]), ci._g(p["output"]))
                 for p in task["train"]]
        r = ci.solve(pairs, ci._g(task["test"][0]["input"]))
        assert r["status"] == "answered" and family in r["survivors"]


def test_tile_turn_answers_its_stored_task_and_refuses_non_square():
    g = ((1, 2), (3, 4))
    assert ci.tile_turn(g, 0) == ((1, 2, 2, 4), (3, 4, 1, 3),
                                  (4, 3, 3, 1), (2, 1, 4, 2))
    assert ci.tile_turn(((1, 2, 3), (4, 5, 6)), 0) is None
    ok, _text, fig = ci.arc_text("7953d61e")
    assert ok and fig["right"] == fig["tests"] and fig["wrong"] == 0
    task = ci.arc_task("7953d61e")
    pairs = [(ci._g(p["input"]), ci._g(p["output"]))
             for p in task["train"]]
    r = ci.solve(pairs, ci._g(task["test"][0]["input"]))
    assert r["status"] == "answered"
    assert "tile_turn" in r["survivors"] and "tile_turn" in r["tested"]


def test_swap_in_objects_answers_its_stored_task_and_refuses_other_counts():
    assert ci.swap_in_objects(((1, 2), (2, 0)), 0) == ((2, 1), (1, 0))
    assert ci.swap_in_objects(((1, 1), (0, 0)), 0) is None
    assert ci.swap_in_objects(((1, 2, 0), (3, 0, 0)), 0) is None
    ok, _text, fig = ci.arc_text("45737921")
    assert ok and fig["right"] == fig["tests"] and fig["wrong"] == 0
    task = ci.arc_task("45737921")
    pairs = [(ci._g(p["input"]), ci._g(p["output"]))
             for p in task["train"]]
    r = ci.solve(pairs, ci._g(task["test"][0]["input"]))
    assert r["status"] == "answered"
    assert "swap_in_objects" in r["survivors"]
    assert r["tested"] == ["swap_in_objects"]


def test_enclosed_fill_by_size_answers_refuses_and_defaults():
    fam = next(f for f in ci.FITTED if f.name == "enclosed_fill_by_size")
    ring1 = ((2, 2, 2, 0, 0), (2, 0, 2, 0, 0), (2, 2, 2, 0, 0),
             (0, 0, 0, 0, 0), (0, 0, 0, 0, 0))
    out1 = ((2, 2, 2, 0, 0), (2, 3, 2, 0, 0), (2, 2, 2, 0, 0),
            (0, 0, 0, 0, 0), (0, 0, 0, 0, 0))
    ring4 = ((2, 2, 2, 2, 0, 0), (2, 0, 0, 2, 0, 0), (2, 0, 0, 2, 0, 0),
             (2, 2, 2, 2, 0, 0), (0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0))
    out4 = ((2, 2, 2, 2, 0, 0), (2, 4, 4, 2, 0, 0), (2, 4, 4, 2, 0, 0),
            (2, 2, 2, 2, 0, 0), (0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0))
    ring2 = ((2, 2, 2, 2, 0, 0), (2, 0, 0, 2, 0, 0), (2, 2, 2, 2, 0, 0),
             (0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0))
    pairs = [(ring1, out1), (ring4, out4)]
    param = fam.fit(pairs, 0)
    out, unread = fam.apply(param, ring2, 0)
    assert out is None and unread == ["enclosed region of size 2"]
    r = ci.solve(pairs, ring2)
    assert r["status"] == "unread" and r["answer"] is None
    assert r["unread"]["enclosed_fill_by_size"] == ["enclosed region of size 2"]
    # one demonstrated fill colour: an unseen size takes that colour
    out1c = ((2, 2, 2, 0, 0), (2, 3, 2, 0, 0), (2, 2, 2, 0, 0),
             (0, 0, 0, 0, 0), (0, 0, 0, 0, 0))
    out4c = ((2, 2, 2, 2, 0, 0), (2, 3, 3, 2, 0, 0), (2, 3, 3, 2, 0, 0),
             (2, 2, 2, 2, 0, 0), (0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0))
    param_c = fam.fit([(ring1, out1c), (ring4, out4c)], 0)
    out_c, unread_c = fam.apply(param_c, ring2, 0)
    assert unread_c == [] and out_c[1][1] == 3 and out_c[1][2] == 3
    ok, _text, fig = ci.arc_text("00dbd492")
    assert ok and fig["right"] == fig["tests"] and fig["wrong"] == 0
    task = ci.arc_task("00dbd492")
    pairs = [(ci._g(p["input"]), ci._g(p["output"]))
             for p in task["train"]]
    r = ci.solve(pairs, ci._g(task["test"][0]["input"]))
    assert r["status"] == "answered"
    assert "enclosed_fill_by_size" in r["survivors"]
    assert "enclosed_fill_by_size" in r["tested"]


def test_lift_objects_moves_objects_up_by_their_height_and_refuses():
    ops = {o.name: o for o in ci.operators()}
    assert len(ci.operators()) == 35 and len(ci.chain_steps()) == 11
    op = ops["lift_objects"]
    assert op.shape_keep and not op.count_keep and not op.composes
    firsts = [o for o in ci.operators()
              if o.name != "identity" and o.composes]
    assert len(firsts) == 32 and "lift_objects" not in {o.name for o in firsts}
    block = ((0, 0, 0, 0), (0, 0, 0, 0), (0, 2, 2, 0), (0, 2, 2, 0),
             (0, 0, 0, 0))
    moved = ((0, 2, 2, 0), (0, 2, 2, 0), (0, 0, 0, 0), (0, 0, 0, 0),
             (0, 0, 0, 0))
    assert ci.lift_objects(block, 0) == moved
    # an object on the top row cannot move up by its height
    top = ((3, 3, 0), (3, 3, 0), (0, 0, 0))
    assert ci.lift_objects(top, 0) is None
    # two objects whose moves land on the same cell refuse, never half move
    clash = ((0, 0, 0), (0, 0, 0), (0, 3, 0), (0, 2, 0), (0, 2, 0))
    assert ci.lift_objects(clash, 0) is None
    ok, _text, fig = ci.arc_text("5521c0d9")
    assert ok and fig["status"] == "right" and fig["wrong"] == 0
    assert fig["right"] == fig["tests"]
    task = ci.arc_task("5521c0d9")
    pairs = [(ci._g(p["input"]), ci._g(p["output"]))
             for p in task["train"]]
    bg = ci.background(pairs)
    assert all(ci.lift_objects(x, bg) == y for x, y in pairs)
    r = ci.solve(pairs, ci._g(task["test"][0]["input"]))
    assert r["status"] == "answered"
    assert "lift_objects" in r["survivors"]
    assert "lift_objects" in r["tested"]


def test_lines_to_hub_draws_lines_from_aligned_markers_and_refuses():
    ops = {o.name: o for o in ci.operators()}
    assert len(ci.operators()) == 35 and len(ci.chain_steps()) == 11
    op = ops["lines_to_hub"]
    assert op.shape_keep and not op.count_keep and not op.composes
    firsts = [o for o in ci.operators()
              if o.name != "identity" and o.composes]
    assert len(firsts) == 32 and "lines_to_hub" not in {o.name for o in firsts}
    # one 2x2 hub at rows 2-3, cols 2-3: 2 draws down its column, 1 draws
    # right along its row, 6 and 5 are not aligned with the hub and stay put
    grid = ((0, 0, 2, 0, 6),
            (0, 0, 0, 0, 0),
            (1, 0, 3, 3, 0),
            (0, 0, 3, 3, 4),
            (0, 5, 0, 0, 0))
    want = ((0, 0, 2, 0, 6),
            (0, 0, 2, 0, 0),
            (1, 1, 3, 3, 0),
            (0, 0, 3, 3, 4),
            (0, 5, 0, 0, 0))
    assert ci.lines_to_hub(grid, 0) == want
    # no hub: every object is a single cell
    assert ci.lines_to_hub(((0, 1), (2, 0)), 0) is None
    # two multi-cell objects: no single hub
    two = ((2, 2, 0, 0), (0, 0, 0, 0), (3, 3, 0, 0), (3, 3, 0, 0))
    assert ci.lines_to_hub(two, 0) is None
    # a line that would cross another object refuses, never paints over it
    cross = ((0, 0, 0, 0, 0),
             (0, 0, 0, 3, 3),
             (2, 0, 5, 3, 3),
             (0, 0, 0, 0, 0))
    assert ci.lines_to_hub(cross, 0) is None
    ok, _text, fig = ci.arc_text("d43fd935")
    assert ok and fig["status"] == "right" and fig["wrong"] == 0
    assert fig["right"] == fig["tests"]
    task = ci.arc_task("d43fd935")
    pairs = [(ci._g(p["input"]), ci._g(p["output"]))
             for p in task["train"]]
    bg = ci.background(pairs)
    assert all(ci.lines_to_hub(x, bg) == y for x, y in pairs)
    r = ci.solve(pairs, ci._g(task["test"][0]["input"]))
    assert r["status"] == "answered"
    assert "lines_to_hub" in r["survivors"]
    assert "lines_to_hub" in r["tested"]
    assert not any("lines_to_hub" in name for name in r["survivors"]
                   if name != "lines_to_hub")


def test_local_rule_candidate_fits_one_stored_task_and_is_not_shipped():
    assert ci.CANDIDATE_FITTED.name == "local_rule_3x3"
    assert ci.CANDIDATE_FITTED.shape_keep
    assert ci.CANDIDATE_FITTED not in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9 and len(ci.operators()) == 35
    assert len(ci.chain_steps()) == 11

    def shadow(ones):
        grid = [[0] * 5 for _ in range(5)]
        for r, c in ones:
            grid[r][c] = 1
        out = [row[:] for row in grid]
        for r in range(5):
            for c in range(5):
                if grid[r][c] == 0 and r > 0 and grid[r - 1][c] == 1:
                    out[r][c] = 2
        return ci._g(grid), ci._g(out)

    a, b = shadow([(2, 2)])
    q, want = shadow([(1, 1)])
    only = (ci.CANDIDATE_FITTED,)
    # positive control: three demonstrations and a shifted query answered
    # right by the candidate alone, tested by leave-one-out
    r = ci.verdict(ci.read_task([(a, b), (a, b), (a, b)], q, fitted=only))
    assert r["status"] == "answered" and r["answer"] == want
    assert r["tested"] == ["local_rule_3x3"]
    # span rule: one demonstration is never tested
    r = ci.verdict(ci.read_task([(a, b)], q, fitted=only))
    assert r["status"] == "untested"
    # unread: a query with two adjacent 1s has unseen 3x3 neighbourhoods
    r = ci.verdict(ci.read_task([(a, b), (a, b), (a, b)],
                                shadow([(2, 2), (2, 3)])[0], fitted=only))
    assert r["status"] == "unread"
    # a non-background cell that changes colour is not fitted
    x = ci._g([[0, 1], [0, 0]])
    y = ci._g([[0, 2], [0, 0]])
    r = ci.verdict(ci.read_task([(x, y)], x, fitted=only))
    assert r["status"] == "unsolved"
    # the stored task it fits: 52 keys, 16 unread on the query, not tested
    task = ci.arc_task("396d80d7")
    pairs = [(ci._g(p["input"]), ci._g(p["output"]))
             for p in task["train"]]
    query = ci._g(task["test"][0]["input"])
    bg = ci.background(pairs, query)
    table = ci.CANDIDATE_FITTED.fit(pairs, bg)
    assert table is not None and len(table) == 52
    out, unread = ci.CANDIDATE_FITTED.apply(table, query, bg)
    assert out is None and len(unread) == 16
    assert ci._loo_tested(ci.CANDIDATE_FITTED, pairs, bg) is False
    # the stored report records the candidate and the shipped tallies stay
    report = cis.current()
    assert report is not None
    cand = report["local_rule_candidate"]
    assert cand["family"] == "local_rule_3x3" and cand["shipped"] is False
    assert cand["arc"]["fits"] == ["396d80d7"]
    assert cand["arc"]["details"]["396d80d7"] == {
        "keys": 52, "unread": 16, "tested": False, "test": "refused"}
    assert cand["arc"]["right"] == report["arc"]["right"]
    assert cand["arc"]["wrong"] == [] and cand["arc"]["refused"] == 40
    assert cand["synthetic"]["in"] == {
        "queries": 1350, "right": 1152, "wrong": 0, "refused": 198}
    assert cand["synthetic"]["out"] == {
        "queries": 450, "right": 0, "wrong": 0, "refused": 450}
    assert cand["synthetic"]["by_demos"]["3"] == {
        "queries": 450, "right": 405, "wrong": 0, "refused": 45}


def test_local_rule_ask_reads_unread_neighbourhoods_and_respects_the_holds():
    for name in ("local_rule_pool", "local_rule_ask_choice",
                 "local_rule_ask_loop"):
        assert name in ci.__all__
    assert ci.CANDIDATE_FITTED not in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9 and len(ci.operators()) == 35
    assert len(ci.chain_steps()) == 11

    def shadow(ones):
        grid = [[0] * 5 for _ in range(5)]
        for r, c in ones:
            grid[r][c] = 1
        out = [row[:] for row in grid]
        for r in range(5):
            for c in range(5):
                if grid[r][c] == 0 and r > 0 and grid[r - 1][c] == 1:
                    out[r][c] = 2
        return ci._g(grid), ci._g(out)

    def rule(g):
        h, w = len(g), len(g[0])
        out = [[g[r][c] if g[r][c] != 0 else 0 for c in range(w)]
               for r in range(h)]
        for r in range(h):
            for c in range(w):
                if g[r][c] == 0 and r > 0 and g[r - 1][c] == 1:
                    out[r][c] = 2
        return tuple(tuple(row) for row in out)

    a, b = shadow([(2, 2)])
    q1, w1 = shadow([(1, 1)])
    q2, w2 = shadow([(2, 2), (2, 3)])
    pairs = [(a, b), (a, b), (a, b)]
    fams = ci.FITTED + (ci.CANDIDATE_FITTED,)
    # a single-1 query is already answered: no probe, no ask
    assert ci.local_rule_pool(pairs, q1) == []
    loop = ci.local_rule_ask_loop(pairs, q1, rule, max_asks=3)
    assert loop["status"] == "answered" and loop["answer"] == w1
    assert loop["asks"] == []
    # a two-1 query is unread: 4 declared probes, one per missing key, in
    # sorted key order, each showing its key at the centre cell
    table = ci.CANDIDATE_FITTED.fit(pairs, 0)
    before = ci.verdict(ci.read_task(pairs, q2, fitted=fams))
    assert before["status"] == "unread"
    pool = ci.local_rule_pool(pairs, q2)
    assert [ci.grid_text(g) for g in pool] == [
        "000/000/011", "000/000/110", "011/000/000", "110/000/000"]
    for g in pool:
        key = ci._neighbourhood_3x3(g, 1, 1, 0)
        assert key not in table and g[1][1] == 0
        assert ci.grid_text(g).replace("/", "") == "".join(
            str(v) for v in key)
    assert ci.local_rule_ask_choice(pairs, q2) == pool[0]
    assert ci.local_rule_ask_choice(pairs, q2, asked=pool) is None
    # the ask loop answers the two-1 query right in 2 asks with 0 wrong
    loop = ci.local_rule_ask_loop(pairs, q2, rule, max_asks=3)
    assert loop["status"] == "answered" and loop["answer"] == w2
    assert len(loop["asks"]) == 2 and loop["no_input"] is False
    assert [a["input"] for a in loop["asks"]] == [
        "000/000/011", "011/000/000"]
    assert loop["asks"][0]["reads"] == 4
    # max_asks=0 leaves the query unread with no ask
    loop = ci.local_rule_ask_loop(pairs, q2, rule, max_asks=0)
    assert loop["status"] == "unread" and loop["asks"] == []
    # a no-output reply adds no demonstration and keeps the candidate, which
    # also gives no output on the probe, as the general no-output rule does
    loop = ci.local_rule_ask_loop(pairs, q2, lambda g: None, max_asks=3)
    assert loop["status"] == "unread" and len(loop["asks"]) == 3
    assert loop["demonstrations"] == 3
    assert loop["survivors"] == ["local_rule_3x3"]
    # a candidate that does not fit gives an empty pool
    x = ci._g([[0, 1], [0, 0]])
    y = ci._g([[0, 2], [0, 0]])
    assert ci.local_rule_pool([(x, y)], x) == []
    # the stored task it fits: 16 unread neighbourhoods, 16 probes, the
    # first probe shows the first missing key at its centre
    task = ci.arc_task("396d80d7")
    pairs = [(ci._g(p["input"]), ci._g(p["output"]))
             for p in task["train"]]
    query = ci._g(task["test"][0]["input"])
    bg = ci.background(pairs, query)
    stored_pool = ci.local_rule_pool(pairs, query, bg)
    assert len(stored_pool) == 16
    assert ci.grid_text(stored_pool[0]) == "177/777/777"
    assert ci._neighbourhood_3x3(stored_pool[0], 1, 1, bg) == (1, 7, 7, 7, 7,
                                                              7, 7, 7, 7)
    # the stored report records the ask and the candidate is still not shipped
    report = cis.current()
    assert report is not None
    ask = report["local_rule_ask"]
    assert ask["family"] == "local_rule_3x3"
    assert ask["shipped"] is False and ask["max_asks"] == 3
    assert ask["queries"] == 1800 and ask["unread"] == 32
    assert ask["right"] == 25 and ask["wrong"] == 0
    assert ask["refused"] == 7 and ask["asks"] == 54
    assert ask["no_input"] == 0
    assert ask["by_demos"]["2"] == {
        "unread": 20, "right": 15, "wrong": 0, "refused": 5, "asks": 37}
    assert ask["by_demos"]["3"] == {
        "unread": 7, "right": 6, "wrong": 0, "refused": 1, "asks": 9}
    assert ask["by_demos"]["4"] == {
        "unread": 5, "right": 4, "wrong": 0, "refused": 1, "asks": 8}
    assert ask["stored"] == {
        "task": "396d80d7", "background": 7, "keys": 52, "unread": 16,
        "pool": 16, "first_probe": "177/777/777",
        "first_key": "177777777", "centre_is_unread_key": True,
        "asked": False}
    assert report["local_rule_candidate"]["shipped"] is False
    assert report["arc"]["right"] == [
        "00dbd492", "1e0a9b12", "45737921", "5521c0d9", "7953d61e",
        "a85d4709", "ae58858e", "b91ae062", "d43fd935", "d631b094"]
    assert report["arc"]["wrong"] == [] and report["arc"]["refused"] == 40
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]


def test_local_rule_ask_needs_works_out_the_seven_refused_queries():
    assert "local_rule_ask_needs" in cis.__all__
    assert ci.CANDIDATE_FITTED not in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9 and len(ci.operators()) == 35
    assert len(ci.chain_steps()) == 11
    fams = ci.FITTED + (ci.CANDIDATE_FITTED,)
    # complete_h 2/3: unread at 3 asks, right at 6 asks by local probes alone
    pairs, (qx, qy), rule = cis.task_with_rule("complete_h", 2003, 2)
    at3 = ci.local_rule_ask_loop(pairs, qx, rule, max_asks=3)
    assert at3["status"] == "unread"
    at6 = ci.local_rule_ask_loop(pairs, qx, rule, max_asks=6)
    assert at6["status"] == "answered" and at6["answer"] == qy
    assert len(at6["asks"]) == 6
    # recolour_by_size 2/14: one local probe refutes the candidate, then the
    # shipped ask answers right in one more ask
    pairs, (qx, qy), rule = cis.task_with_rule("recolour_by_size", 2014, 2)
    local = ci.local_rule_ask_loop(pairs, qx, rule, max_asks=12)
    assert local["status"] == "unread" and len(local["asks"]) == 1
    assert local["survivors"] == ["recolour_by_size"]
    demos = cis._demos_after_asks(pairs, local["asks"])
    shipped = ci.ask_loop(demos, qx, rule, max_asks=3)
    assert shipped["status"] == "answered" and shipped["answer"] == qy
    assert len(shipped["asks"]) == 1
    # enclosed_fill 2/4 and 3/27: ambiguous after 4 and 2 local asks, then
    # five separating asks from the declared pools with the combined survivors
    for seed, d, want_local in ((2004, 2, 4), (3027, 3, 2)):
        pairs, (qx, qy), rule = cis.task_with_rule("enclosed_fill", seed, d)
        local = ci.local_rule_ask_loop(pairs, qx, rule, max_asks=12)
        assert local["status"] == "ambiguous"
        assert len(local["asks"]) == want_local
        demos = cis._demos_after_asks(pairs, local["asks"])
        sep = cis._separating_asks(demos, qx, rule, 5)
        assert sep["verdict"]["status"] == "answered"
        assert sep["verdict"]["answer"] == qy
        assert len(sep["asks"]) == 5
    # the stored report records what the 7 need and the shipped block of §19
    # is unchanged
    report = cis.current()
    assert report is not None
    needs = report["local_rule_ask_needs"]
    assert needs["family"] == "local_rule_3x3" and needs["shipped"] is False
    assert needs["max_local_asks"] == 12
    assert needs["max_shipped_asks"] == 3
    assert needs["max_separating_asks"] == 8
    assert needs["queries"] == 7 and needs["right"] == 7
    assert needs["wrong"] == 0 and needs["refused"] == 0
    assert needs["asks"] == 41 and needs["local_asks"] == 25
    assert needs["shipped_asks"] == 1 and needs["separating_asks"] == 15
    assert needs["more_local"] == 3 and needs["shipped_after_local"] == 1
    assert needs["separating_after_local"] == 3

    def row(family, d, q, seed, at3, need, la, sa, pa, surv):
        return {"family": family, "demos": d, "query": q, "seed": seed,
                "status_at_3": at3, "need": need, "local_asks": la,
                "shipped_asks": sa, "separating_asks": pa,
                "status": "answered", "grade": "right", "survivors": surv}

    assert needs["list"] == [
        row("complete_h", 2, 3, 2003, "unread", "more_local", 6, 0, 0,
            ["complete_h", "complete_h then complete_h"]),
        row("complete_h", 4, 2, 4002, "unread", "more_local", 4, 0, 0,
            ["complete_h", "complete_h then complete_h"]),
        row("recolour_by_size", 2, 14, 2014, "unread",
            "shipped_after_local", 1, 1, 0, ["recolour_by_size"]),
        row("enclosed_fill", 2, 4, 2004, "unread",
            "separating_after_local", 4, 0, 5,
            ["enclosed_fill", "enclosed_fill_by_size"]),
        row("enclosed_fill", 2, 17, 2017, "unread", "more_local", 4, 0, 0,
            ["enclosed_fill", "enclosed_fill_by_size", "local_rule_3x3"]),
        row("enclosed_fill", 2, 21, 2021, "unread",
            "separating_after_local", 4, 0, 5,
            ["enclosed_fill", "enclosed_fill_by_size"]),
        row("enclosed_fill", 3, 27, 3027, "ambiguous",
            "separating_after_local", 2, 0, 5,
            ["enclosed_fill", "enclosed_fill_by_size"]),
    ]
    ask = report["local_rule_ask"]
    assert ask["queries"] == 1800 and ask["unread"] == 32
    assert ask["right"] == 25 and ask["wrong"] == 0
    assert ask["refused"] == 7 and ask["asks"] == 54
    assert report["arc"]["wrong"] == [] and report["arc"]["refused"] == 40
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]


def test_local_rule_small_class_has_few_parameters_and_is_not_shipped():
    assert "CANDIDATE_SMALL" in ci.__all__
    assert "local_rule_small" in cis.__all__
    assert ci.CANDIDATE_SMALL.name == "local_rule_small"
    assert ci.CANDIDATE_SMALL.shape_keep
    assert ci.CANDIDATE_SMALL not in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9 and len(ci.operators()) == 35
    assert len(ci.chain_steps()) == 11

    def shadow(ones):
        grid = [[0] * 5 for _ in range(5)]
        for r, c in ones:
            grid[r][c] = 1
        out = [row[:] for row in grid]
        for r in range(5):
            for c in range(5):
                if grid[r][c] == 0 and r > 0 and grid[r - 1][c] == 1:
                    out[r][c] = 2
        return ci._g(grid), ci._g(out)

    a, b = shadow([(2, 2)])
    q, want = shadow([(1, 1)])
    only = (ci.CANDIDATE_SMALL,)
    # positive control: three demonstrations and a shifted query answered
    # right by the class alone, tested by leave-one-out
    r = ci.verdict(ci.read_task([(a, b), (a, b), (a, b)], q, fitted=only))
    assert r["status"] == "answered" and r["answer"] == want
    assert r["tested"] == ["local_rule_small"]
    # the class fits two consistent rules on the shadow control
    rules = ci.CANDIDATE_SMALL.fit([(a, b)], 0)
    assert rules == (("shadow", -1, 0, 2), ("trigger", -1, 0, 1, 2))
    # span rule: one demonstration is never tested
    r = ci.verdict(ci.read_task([(a, b)], q, fitted=only))
    assert r["status"] == "untested"
    # a query with colour 3 above: the two consistent rules disagree there
    g3 = [[0] * 5 for _ in range(5)]
    g3[0][1] = 3
    q3 = ci._g(g3)
    out3, unread3 = ci.CANDIDATE_SMALL.apply(rules, q3, 0)
    assert out3 is None and unread3 == ["local rule at 1,1"]
    r = ci.verdict(ci.read_task([(a, b), (a, b), (a, b)], q3, fitted=only))
    assert r["status"] == "unread"
    assert r["unread"]["local_rule_small"] == ["local rule at 1,1"]
    # no fit: non-background change, shape change, no consistent rule
    x = ci._g([[0, 1], [0, 0]])
    assert ci.CANDIDATE_SMALL.fit([(x, ci._g([[0, 2], [0, 0]]))], 0) is None
    assert ci.CANDIDATE_SMALL.fit([(a, b[:4])], 0) is None
    assert ci.CANDIDATE_SMALL.fit([(ci._g([[0]]), ci._g([[2]]))], 0) is None
    # the stored report records the class and the shipped tallies stay
    report = cis.current()
    assert report is not None
    small = report["local_rule_small"]
    assert small["family"] == "local_rule_small"
    assert small["shipped"] is False
    assert small["rule_shapes"] == ["copy", "shadow", "trigger", "count"]
    assert small["rules"] == {"copy": 8, "shadow": 72, "trigger": 576,
                              "count": 72, "total": 728}
    assert small["arc"]["fits"] == []
    assert small["arc"]["right"] == report["arc"]["right"]
    assert small["arc"]["wrong"] == [] and small["arc"]["refused"] == 40
    assert small["own"]["fits"] == 20
    assert small["own"]["right"] == 5 and small["own"]["wrong"] == 11
    assert small["own"]["unread"] == 4
    assert len(small["own"]["list"]) == 20
    assert small["own"]["list"][0] == {
        "family": "gravity_down", "demos": 2, "query": 11,
        "seed": 2011, "rules": 488, "grade": "unread"}
    syn = small["synthetic"]
    assert syn["in"] == {"queries": 1350, "right": 1172, "wrong": 0,
                         "refused": 178}
    assert syn["out"] == {"queries": 450, "right": 0, "wrong": 0,
                          "refused": 450}
    assert syn["by_demos"]["2"] == {"queries": 450, "right": 334,
                                    "wrong": 0, "refused": 116}
    assert syn["by_demos"]["3"] == {"queries": 450, "right": 409,
                                    "wrong": 0, "refused": 41}
    assert syn["by_demos"]["4"] == {"queries": 450, "right": 429,
                                    "wrong": 0, "refused": 21}
    assert syn["statuses"] == {"answered": 1172, "unread": 26,
                               "ambiguous": 133, "untested": 105,
                               "unsolved": 364}
    assert syn["span_rule"] == {"prevented": 90, "cost": 15}
    assert syn["invariant"] == {"skipped": 642422, "changed": 0}
    assert syn["first_take_wrong"] == 2
    assert report["synthetic"]["totals"]["shipped"]["in"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]


def test_frame_probe_tests_a_wrong_fitting_hypothesis_in_one_ask():
    for name in ("frame_probe_pool", "frame_ask_choice", "frame_ask_loop"):
        assert name in ci.__all__
    assert "frame_ask" in cis.__all__
    assert ci.CANDIDATE_FITTED not in ci.FITTED
    assert ci.CANDIDATE_SMALL not in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9 and len(ci.operators()) == 35
    assert len(ci.chain_steps()) == 11

    # enclosed_fill 2/4: after 4 local asks the pool holds 4 readable frames,
    # the choice is the 4x4 frame of 5s, and one ask refutes the candidate
    pairs, (qx, qy), rule = cis.task_with_rule("enclosed_fill", 2004, 2)
    local = ci.local_rule_ask_loop(pairs, qx, rule, max_asks=12)
    assert local["status"] == "ambiguous" and len(local["asks"]) == 4
    demos = cis._demos_after_asks(pairs, local["asks"])
    bg = ci.background(demos, qx)
    assert len(ci.frame_probe_pool(demos, qx, bg)) == 4
    assert ci.frame_ask_choice(demos, qx, bg=bg) == \
        ci.parse_grid("5555/5005/5005/5555")
    loop = ci.frame_ask_loop(demos, qx, rule, max_asks=3)
    assert loop["status"] == "answered" and loop["answer"] == qy
    assert loop["survivors"] == ["enclosed_fill", "enclosed_fill_by_size"]
    assert len(loop["asks"]) == 1
    a = loop["asks"][0]
    assert a["input"] == "5555/5005/5005/5555"
    assert a["candidate"] == "5555/5005/5005/5555"
    assert a["reply"] == "5555/5775/5775/5555"
    assert a["refutes"] is True
    # max_asks=0 stays ambiguous with 0 asks
    z = ci.frame_ask_loop(demos, qx, rule, max_asks=0)
    assert z["status"] == "ambiguous" and z["asks"] == []
    # a no-output reply adds no demonstration and drops the readable survivors
    n = ci.frame_ask_loop(demos, qx, lambda g: None, max_asks=3)
    assert len(n["asks"]) == 1 and n["status"] == "unsolved"
    assert n["demonstrations"] == len(demos)

    # enclosed_fill 2/21: pool of 7, one ask right
    pairs, (qx, qy), rule = cis.task_with_rule("enclosed_fill", 2021, 2)
    local = ci.local_rule_ask_loop(pairs, qx, rule, max_asks=12)
    demos = cis._demos_after_asks(pairs, local["asks"])
    bg = ci.background(demos, qx)
    assert len(ci.frame_probe_pool(demos, qx, bg)) == 7
    assert ci.frame_ask_choice(demos, qx, bg=bg) == \
        ci.parse_grid("9999/9009/9009/9999")
    loop = ci.frame_ask_loop(demos, qx, rule, max_asks=3)
    assert loop["status"] == "answered" and loop["answer"] == qy
    assert len(loop["asks"]) == 1
    assert loop["asks"][0]["candidate"] == "9999/9009/9009/9999"
    assert loop["asks"][0]["reply"] == "9999/9559/9559/9999"

    # enclosed_fill 3/27: pool of 7, the 5x5 frame, one ask right
    pairs, (qx, qy), rule = cis.task_with_rule("enclosed_fill", 3027, 3)
    local = ci.local_rule_ask_loop(pairs, qx, rule, max_asks=12)
    demos = cis._demos_after_asks(pairs, local["asks"])
    bg = ci.background(demos, qx)
    assert len(ci.frame_probe_pool(demos, qx, bg)) == 7
    assert ci.frame_ask_choice(demos, qx, bg=bg) == \
        ci.parse_grid("22222/20002/20002/22222")
    loop = ci.frame_ask_loop(demos, qx, rule, max_asks=3)
    assert loop["status"] == "answered" and loop["answer"] == qy
    assert loop["survivors"] == ["enclosed_fill", "enclosed_fill_by_size"]
    assert len(loop["asks"]) == 1
    assert loop["asks"][0]["candidate"] == "22222/24042/24042/22222"
    assert loop["asks"][0]["reply"] == "22222/24442/24442/22222"

    # the pool is empty when the candidate does not fit, and only readable
    # non-demonstration frames are kept
    x = ci._g([[0, 1], [0, 0]])
    assert ci.frame_probe_pool([(x, ci._g([[0, 2], [0, 0]]))], x) == []
    ring = ci._g([[5, 5, 5], [5, 0, 5], [5, 5, 5]])
    filled = ci._g([[5, 5, 5], [5, 7, 5], [5, 5, 5]])
    assert ci.frame_probe_pool([(ring, filled)], ring) == []

    # the stored report records the block and the shipped tallies stay
    report = cis.current()
    assert report is not None
    fa = report["frame_ask"]
    assert fa["family"] == "local_rule_3x3" and fa["shipped"] is False
    assert fa["max_local_asks"] == 12
    assert fa["max_shipped_asks"] == 3
    assert fa["max_frame_asks"] == 3
    assert fa["queries"] == 7 and fa["right"] == 7
    assert fa["wrong"] == 0 and fa["refused"] == 0
    assert fa["asks"] == 29 and fa["local_asks"] == 25
    assert fa["shipped_asks"] == 1 and fa["frame_asks"] == 3
    assert fa["more_local"] == 3 and fa["shipped_after_local"] == 1
    assert fa["frame_after_local"] == 3
    assert len(fa["list"]) == 7
    rows = {(r["family"], r["demos"], r["query"]): r
            for r in fa["list"]}
    r24 = rows[("enclosed_fill", 2, 4)]
    assert r24["need"] == "frame_after_local"
    assert r24["local_asks"] == 4 and r24["frame_asks"] == 1
    assert r24["frame_pool"] == 4 and r24["grade"] == "right"
    assert r24["frames"] == [{"input": "5555/5005/5005/5555",
                              "candidate": "5555/5005/5005/5555",
                              "reply": "5555/5775/5775/5555",
                              "refutes": True, "status": "answered"}]
    r221 = rows[("enclosed_fill", 2, 21)]
    assert r221["frame_pool"] == 7
    assert r221["frames"][0]["input"] == "9999/9009/9009/9999"
    assert r221["frames"][0]["reply"] == "9999/9559/9559/9999"
    r327 = rows[("enclosed_fill", 3, 27)]
    assert r327["local_asks"] == 2 and r327["frame_pool"] == 7
    assert r327["frames"][0]["input"] == "22222/20002/20002/22222"
    assert r327["frames"][0]["reply"] == "22222/24442/24442/22222"
    assert rows[("complete_h", 2, 3)]["local_asks"] == 6
    assert rows[("complete_h", 4, 2)]["local_asks"] == 4
    assert rows[("enclosed_fill", 2, 17)]["local_asks"] == 4
    r2014 = rows[("recolour_by_size", 2, 14)]
    assert r2014["local_asks"] == 1 and r2014["shipped_asks"] == 1
    assert report["synthetic"]["totals"]["shipped"]["in"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert report["local_rule_small"]["own"]["fits"] == 20
    assert report["local_rule_ask_needs"]["asks"] == 41
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]


def test_tool_arc_reads_a_stored_task():
    assert "1e0a9b12" in ci.arc_names()
    t = run_tool("tool arc 1e0a9b12")
    assert t.ok and t.figures.get("status") == "right", t.text
    assert "RIGHT" in t.text
    ok, _text, fig = ci.arc_text("1e0a9b12")
    assert ok and fig["right"] == fig["tests"] and fig["wrong"] == 0
    u = run_tool("tool arc 00000000")
    assert not u.ok
    assert not ci.arc_text("00000000")[0]


def test_the_english_openings_reach_the_tools():
    assert phrase_tool("Solve the ARC task 1e0a9b12") == "tool arc 1e0a9b12"
    assert phrase_tool(f"induce the rule from {_RECOLOUR}") == \
        f"tool induce {_RECOLOUR}"
    assert phrase_tool(f"please infer the rule in {_RECOLOUR}") == \
        f"tool induce {_RECOLOUR}"
    assert phrase_tool("what is the anchor kappa") == "tool kappa"


def test_stored_measurement_when_current():
    r = cis.current()
    if r is None:
        return
    for mark in ("C1", "C5", "C6", "R1", "B", "T"):
        assert r["marks"][mark], mark
    assert r["synthetic"]["totals"]["shipped"]["in"]["wrong"] == 0
    assert r["arc"]["wrong"] == []
    assert r["binary"]["same_router"] == r["binary"]["queries"]


def test_invariant_refute_tests_a_wrong_fitting_hypothesis_without_an_ask():
    for name in ("invariant_breaks", "refute_by_invariant"):
        assert name in ci.__all__
    assert "invariant_refute" in cis.__all__
    assert ci.CANDIDATE_FITTED not in ci.FITTED
    assert ci.CANDIDATE_SMALL not in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9 and len(ci.operators()) == 35
    assert len(ci.chain_steps()) == 11

    # controls: demos keep shape, counts and no new colour
    x = ci._g([[1, 0], [0, 0]])
    y = ci._g([[0, 1], [0, 0]])
    q = ci._g([[1, 0], [0, 0]])
    assert ci.invariant_breaks([(x, y)], q, None) == ()
    assert ci.invariant_breaks([(x, y)], q, ci._g([[1, 0, 0, 0]])) == \
        ("shape",)
    assert ci.invariant_breaks([(x, y)], q, ci._g([[1, 1], [0, 0]])) == \
        ("counts",)
    assert ci.invariant_breaks([(x, y)], q, ci._g([[1], [0]])) == \
        ("shape", "counts")
    y2 = ci._g([[1, 1], [0, 0]])
    assert ci.invariant_breaks([(x, y2)], q, ci._g([[1, 2], [0, 0]])) == \
        ("new_colour",)
    y3 = ci._g([[1, 0, 0, 0]])
    assert "shape" not in ci.invariant_breaks([(x, y3)], q,
                                             ci._g([[1], [0]]))

    # unread, no-output and no-break survivors are kept; the reading is copied
    s_shape = ci.Survivor("bad_shape", "fitted", ci._g([[1, 0, 0, 0]]),
                          [], True)
    s_counts = ci.Survivor("bad_counts", "fitted", ci._g([[1, 1], [0, 0]]),
                           [], True)
    s_ok = ci.Survivor("good", "operator", y, [], True)
    s_none = ci.Survivor("none", "steps", None, [], True)
    s_unread = ci.Survivor("unread", "fitted", ci._g([[1, 0, 0, 0]]),
                           ["key"], True)
    reading = {"background": 0, "invariants": ci.read_invariants([(x, y)]),
               "survivors": [s_ok, s_shape, s_counts, s_none, s_unread],
               "skipped_by_invariant": 0, "tried": 1,
               "demonstrations": 1, "chain": {"ran": False}}
    r2 = ci.refute_by_invariant([(x, y)], q, reading)
    assert [s.name for s in r2["survivors"]] == ["good", "none", "unread"]
    assert r2["refuted"] == [
        {"name": "bad_shape", "kind": "fitted", "breaks": ["shape"]},
        {"name": "bad_counts", "kind": "fitted", "breaks": ["counts"]}]
    assert r2["background"] == 0 and len(reading["survivors"]) == 5

    # complete_h 3/17: local_rule_small is refuted by new_colour without an ask
    pairs, (qx, qy), _rule = cis.task_with_rule("complete_h", 3017, 3)
    rd = ci.read_task(pairs, qx, fitted=ci.FITTED + (ci.CANDIDATE_SMALL,))
    assert ci.verdict(rd)["status"] == "ambiguous"
    rr = ci.refute_by_invariant(pairs, qx, rd)
    assert {"name": "local_rule_small", "kind": "fitted",
            "breaks": ["new_colour"]} in rr["refuted"]
    assert ci.verdict(rr)["status"] == "answered"
    assert ci.verdict(rr)["answer"] == qy

    # enclosed_fill 2/4: the local table breaks no demonstration invariant
    pairs, (qx, qy), rule = cis.task_with_rule("enclosed_fill", 2004, 2)
    local = ci.local_rule_ask_loop(pairs, qx, rule, max_asks=12)
    demos = cis._demos_after_asks(pairs, local["asks"])
    bg = ci.background(demos, qx)
    p = ci.CANDIDATE_FITTED.fit(demos, bg)
    out, _un = ci.CANDIDATE_FITTED.apply(p, qx, bg)
    assert out is not None
    assert ci.invariant_breaks(demos, qx, out) == ()

    # the stored report records the block and the shipped tallies stay
    report = cis.current()
    assert report is not None
    ir = report["invariant_refute"]
    assert ir["shipped"] is False and ir["decision"] == "not_shipped"
    assert ir["labels"] == ["shipped", "local_rule_3x3", "local_rule_small"]
    sh = ir["synthetic"]["shipped"]
    assert sh["base"]["in"] == {"right": 1183, "wrong": 0, "refused": 167}
    assert sh["base"]["out"] == {"right": 0, "wrong": 0, "refused": 450}
    assert sh["refined"]["in"] == {"right": 1183, "wrong": 0,
                                   "refused": 167}
    assert sh["refined"]["out"] == {"right": 0, "wrong": 1,
                                    "refused": 449}
    assert sh["refuted_queries"] == 11
    assert sh["refuted_survivors"] == 17
    assert sh["refuted_wrong"] == 9 and sh["refuted_right"] == 8
    assert sh["changed"] == 9 and len(sh["list"]) == 9
    rows = {(r["family"], r["demos"], r["query"]): r for r in sh["list"]}
    r34 = rows[("complete_h", 3, 4)]
    assert r34["from_status"] == "ambiguous"
    assert r34["to_status"] == "answered" and r34["to_grade"] == "right"
    r218 = rows[("chain4", 2, 18)]
    assert r218["from_status"] == "answered"
    assert r218["from_grade"] == "right" and r218["to_status"] == "unsolved"
    assert r218["to_grade"] == "refused"
    r27 = rows[("translate_right", 2, 7)]
    assert r27["from_status"] == "ambiguous"
    assert r27["to_status"] == "answered" and r27["to_grade"] == "wrong"
    assert ir["accidental"] == {"shape": 4, "counts": 2, "new_colour": 4}
    assert len(ir["accidental_list"]) == 10
    c3 = ir["synthetic"]["local_rule_3x3"]
    assert c3["refined"]["in"] == {"right": 1151, "wrong": 0,
                                   "refused": 199}
    assert c3["refined"]["out"] == {"right": 0, "wrong": 1,
                                    "refused": 449}
    assert c3["refuted_queries"] == 11 and c3["refuted_survivors"] == 17
    csm = ir["synthetic"]["local_rule_small"]
    assert csm["refined"]["in"] == {"right": 1173, "wrong": 0,
                                    "refused": 177}
    assert csm["refined"]["out"] == {"right": 0, "wrong": 1,
                                     "refused": 449}
    assert csm["refuted_queries"] == 12
    assert csm["refuted_survivors"] == 18
    cf3 = ir["candidate_fits"]["local_rule_3x3"]
    assert cf3["fits"] == 41 and cf3["wrong"] == 6
    assert cf3["unread"] == 32 and cf3["wrong_refuted"] == 0
    cfs = ir["candidate_fits"]["local_rule_small"]
    assert cfs["fits"] == 20 and cfs["wrong"] == 11
    assert cfs["unread"] == 4 and cfs["wrong_refuted"] == 1
    assert cfs["list"] == [{"family": "complete_h", "demos": 3,
                            "query": 17, "seed": 3017,
                            "breaks": ["new_colour"]}]
    assert ir["refused_seven"]["queries"] == 7
    assert ir["refused_seven"]["refuted"] == 0
    assert all(r["breaks"] == [] for r in ir["refused_seven"]["list"])
    for label in ("shipped", "local_rule_3x3", "local_rule_small"):
        a = ir["arc"][label]
        assert a["tasks"] == 50
        assert a["base"] == {"right": 10, "wrong": 0, "refused": 40}
        assert a["refined"] == {"right": 10, "wrong": 0, "refused": 40}
        assert a["refuted_queries"] == 0 and a["changed"] == 0
    assert report["synthetic"]["totals"]["shipped"]["in"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]


def test_ask_coverage_measures_the_declared_asking_continuation():
    assert "ask_coverage" in cis.__all__
    assert ci.CANDIDATE_FITTED not in ci.FITTED
    assert ci.CANDIDATE_SMALL not in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9 and len(ci.operators()) == 35
    assert len(ci.chain_steps()) == 11

    report = cis.current()
    assert report is not None
    ac = report["ask_coverage"]
    assert ac["family"] == "local_rule_3x3" and ac["shipped"] is False
    assert ac["max_local_asks"] == 12
    assert ac["max_shipped_asks"] == 3 and ac["max_frame_asks"] == 3
    assert ac["baseline"] == {"answered": 1183, "unread": 24,
                             "ambiguous": 123, "untested": 15,
                             "unsolved": 5}
    assert ac["queries"] == 147 and ac["askable"] == 147
    assert ac["refused_before"] == 167
    assert ac["right"] == 137 and ac["wrong"] == 0 and ac["refused"] == 10
    assert ac["asks"] == 156 and ac["local_asks"] == 10
    assert ac["shipped_asks"] == 146 and ac["frame_asks"] == 0
    assert ac["more_local"] == 5 and ac["shipped_after_local"] == 132
    assert ac["frame_after_local"] == 0 and ac["still_refused"] == 10
    assert ac["coverage"] == {
        "of": 1350,
        "before": {"right": 1183, "wrong": 0, "refused": 167},
        "after": {"right": 1320, "wrong": 0, "refused": 30}}
    assert ac["by_demos"]["2"] == {
        "queries": 94, "right": 87, "wrong": 0, "refused": 7,
        "asks": 103, "local_asks": 9, "shipped_asks": 94,
        "frame_asks": 0}
    assert ac["by_demos"]["3"] == {
        "queries": 34, "right": 33, "wrong": 0, "refused": 1,
        "asks": 34, "local_asks": 1, "shipped_asks": 33,
        "frame_asks": 0}
    assert ac["by_demos"]["4"] == {
        "queries": 19, "right": 17, "wrong": 0, "refused": 2,
        "asks": 19, "local_asks": 0, "shipped_asks": 19,
        "frame_asks": 0}
    assert ac["ask_histogram"] == {"1": 140, "2": 5, "3": 2}
    assert ac["stages"]["local"] == {
        "max_asks": 12, "right": 5, "wrong": 0, "refused": 142,
        "asks": 10}
    assert ac["stages"]["shipped"] == {
        "max_asks": 3, "right": 137, "wrong": 0, "refused": 10,
        "asks": 151}
    assert ac["stages"]["frame"] == {
        "max_asks": 3, "right": 0, "wrong": 0, "refused": 147,
        "asks": 0}

    rows = {(r["family"], r["demos"], r["query"]): r for r in ac["list"]}
    assert len(rows) == 147
    for key, asks in ((("gravity_down", 2, 11), 3),
                      (("complete_h", 2, 0), 1),
                      (("complete_h", 2, 7), 1),
                      (("complete_h", 2, 25), 3),
                      (("complete_h", 3, 4), 1)):
        row = rows[key]
        assert row["need"] == "more_local" and row["grade"] == "right"
        assert row["local_asks"] == asks
        assert row["shipped_asks"] == 0 and row["frame_asks"] == 0
    r214 = rows[("recolour_by_size", 2, 14)]
    assert r214["need"] == "shipped_after_local"
    assert r214["local_asks"] == 1 and r214["shipped_asks"] == 1
    assert r214["grade"] == "right"
    refused = [r for r in ac["list"] if r["grade"] == "refused"]
    assert len(refused) == 10
    assert all(r["family"] == "count_bar" for r in refused)
    assert all(r["start_status"] == "ambiguous" for r in refused)
    assert all(r["need"] == "still_refused" for r in refused)
    assert {(r["demos"], r["query"]) for r in refused} == {
        (2, 1), (2, 5), (2, 13), (2, 19), (2, 23), (2, 26), (2, 29),
        (3, 19), (4, 20), (4, 28)}
    unsolved = [r for r in refused if r["status"] == "unsolved"]
    assert len(unsolved) == 9 and all(r["survivors"] == []
                                       for r in unsolved)
    r229 = rows[("count_bar", 2, 29)]
    assert r229["status"] == "ambiguous"
    assert len(r229["survivors"]) == 27

    assert report["synthetic"]["totals"]["shipped"]["in"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert report["synthetic"]["totals"]["shipped"]["out"] == {
        "queries": 450, "right": 0, "wrong": 0, "refused": 450}
    assert report["frame_ask"]["asks"] == 29
    assert report["invariant_refute"]["decision"] == "not_shipped"
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]


def test_count_probe_ordering_diagnoses_and_settles_the_ten_count_bar_refusals():
    for name in ("count_probe_pool", "count_ask_choice", "count_ask_loop"):
        assert name in ci.__all__
    assert "count_bar_ask" in cis.__all__
    assert ci.CANDIDATE_FITTED not in ci.FITTED
    assert ci.CANDIDATE_SMALL not in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9 and len(ci.operators()) == 35
    assert len(ci.chain_steps()) == 11

    pairs, (qx, qy), rule = cis.task_with_rule("count_bar", 2001, 2)
    bg = ci.background(pairs, qx)
    pool = ci.count_probe_pool(pairs, qx, bg)
    assert [ci.grid_text(g) for g in pool] == [
        "330/000/003", "303/000/003", "303/000/000"]
    assert ci.count_probe_pool([], ((0, 0), (0, 0)), 0) == []
    assert [ci.grid_text(g) for g in
            ci.count_probe_pool([], ci.parse_grid("330/000/003"), 0)] == [
        "303/000/003", "303/000/000"]

    r0 = ci.read_task(pairs, qx)
    choice = ci.count_ask_choice(pairs, qx, r0)
    assert choice is not None
    assert ci.grid_text(choice["input"]) == "303/000/000"
    assert choice["survivors"] == 99 and choice["separates"] is True
    assert choice["splits"] == 8 and choice["worst_answers"] == 1
    assert choice["worst_survivors"] == 56 and choice["decides"] is True
    assert ci.count_ask_choice(
        pairs, qx, {"survivors": [], "background": 0}) is None

    loop = ci.count_ask_loop(pairs, qx, rule, max_asks=3)
    assert loop["status"] == "answered" and loop["answer"] == qy
    assert len(loop["asks"]) == 1 and loop["no_input"] is False
    assert loop["asks"][0]["input"] == "303/000/000"
    assert loop["asks"][0]["reply"] == "33"
    assert loop["asks"][0]["after"] == 56
    assert len(loop["survivors"]) == 56 and loop["demonstrations"] == 3
    loop0 = ci.count_ask_loop(pairs, qx, rule, max_asks=0)
    assert loop0["status"] == "ambiguous" and loop0["asks"] == []
    assert len(loop0["survivors"]) == 99
    loopn = ci.count_ask_loop(pairs, qx, lambda g: None, max_asks=3)
    assert loopn["status"] == "unsolved" and len(loopn["asks"]) == 1
    assert loopn["demonstrations"] == 2 and loopn["survivors"] == []
    old = ci.ask_loop(pairs, qx, rule, max_asks=3, count_probes=False)
    assert old["status"] == "unsolved" and len(old["asks"]) == 1
    shipped = ci.ask_loop(pairs, qx, rule, max_asks=3)
    assert shipped == loop

    report = cis.current()
    assert report is not None
    b = report["count_bar_ask"]
    assert b["shipped"] is False and b["max_asks"] == 3
    assert b["queries"] == 1350 and b["askable"] == 147
    assert b["baseline"] == {"answered": 1183, "unread": 24,
                             "ambiguous": 123, "untested": 15,
                             "unsolved": 5}
    assert b["old"] == {"right": 137, "wrong": 0, "refused": 10,
                        "asks": 151, "ask_histogram": {"1": 143, "2": 4}}
    assert b["new"]["right"] == 147 and b["new"]["wrong"] == 0
    assert b["new"]["refused"] == 0 and b["new"]["asks"] == 149
    assert b["new"]["ask_histogram"] == {"1": 145, "2": 2}
    assert b["new"]["by_demos"]["2"] == {
        "queries": 94, "right": 94, "wrong": 0, "refused": 0, "asks": 96}
    assert b["new"]["by_demos"]["3"] == {
        "queries": 34, "right": 34, "wrong": 0, "refused": 0, "asks": 34}
    assert b["new"]["by_demos"]["4"] == {
        "queries": 19, "right": 19, "wrong": 0, "refused": 0, "asks": 19}
    assert [(r["family"], r["demos"], r["query"], r["asks"], r["grade"])
            for r in b["new"]["two_ask"]] == [
        ("count_bar", 2, 8, 2, "right"), ("count_bar", 2, 27, 2, "right")]
    assert b["coverage"] == {
        "of": 1350,
        "before": {"right": 1183, "wrong": 0, "refused": 167},
        "after": {"right": 1330, "wrong": 0, "refused": 20}}
    ref = b["refused"]
    assert ref["queries"] == 10 and ref["right"] == 10
    assert ref["wrong"] == 0 and ref["refused"] == 0 and ref["asks"] == 10
    rows = {(r["demos"], r["query"]): r for r in ref["list"]}
    assert set(rows) == {(2, 1), (2, 5), (2, 13), (2, 19), (2, 23),
                         (2, 26), (2, 29), (3, 19), (4, 20), (4, 28)}
    assert all(r["new_status"] == "answered" and r["new_grade"] == "right"
               for r in rows.values())
    assert sum(1 for r in rows.values()
               if r["old_status"] == "unsolved") == 9
    assert sum(1 for r in rows.values()
               if r["first_predicting"] == 0) == 8
    assert all(1 in r["first_probe_colours"] for r in rows.values()
               if r["first_predicting"] == 0)

    r21 = rows[(2, 1)]
    assert r21["first_pool"] == "candidate"
    assert r21["first_input"] == "10000/00303/00000/00000/00000/00000"
    assert r21["first_reply"] == "333"
    assert r21["first_probe_colours"] == [1, 3]
    assert r21["query_colours"] == [3]
    assert r21["first_after"] == "unsolved"
    assert r21["first_after_survivors"] == 0
    assert r21["old_survivors"] == 0 and r21["old_no_input"] is False
    assert r21["new_asks"][0]["input"] == "303/000/000"
    assert r21["new_asks"][0]["reply"] == "33"
    assert r21["new_survivors"] == 56

    r25 = rows[(2, 5)]
    assert len(r25["old_asks"]) == 2 and r25["old_status"] == "unsolved"
    assert r25["first_probe_colours"] == [5]
    assert r25["first_predicting"] == 26
    assert r25["first_after"] == "ambiguous"
    assert r25["first_after_survivors"] == 26
    assert r25["old_asks"][1]["input"] == "10000/00000/00000/00000/00000"
    assert r25["old_asks"][1]["reply"] == "5"
    assert r25["old_asks"][1]["after"] == 0
    assert r25["new_asks"][0]["input"] == "55000/00000/00000/00000/00000"
    assert r25["new_asks"][0]["reply"] == "5"
    assert r25["new_survivors"] == 25

    r229 = rows[(2, 29)]
    assert r229["old_status"] == "ambiguous"
    assert r229["old_survivors"] == 27 and r229["old_no_input"] is True
    assert r229["first_pool"] == "fallback"
    assert r229["first_input"] == "880000/000000/000000/000000/000000"
    assert r229["first_reply"] == "8" and r229["first_predicting"] == 27
    assert r229["first_after"] == "ambiguous"
    assert r229["first_after_survivors"] == 27
    assert r229["new_asks"][0]["input"] == "808/000/008"
    assert r229["new_asks"][0]["reply"] == "888"
    assert r229["new_survivors"] == 52

    assert report["synthetic"]["totals"]["shipped"]["in"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert report["ask_coverage"]["right"] == 137
    assert report["frame_ask"]["asks"] == 29
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]


def test_shipping_decision_and_controls_match_phase_503_pre_registration():
    assert "shipping_decision" in cis.__all__
    report = cis.current()
    assert report is not None
    d = report["shipping_decision"]
    assert d["rule"] == (
        "ship only if adds at least 1 right answer with 0 wrong, loses no "
        "right answer, uses no more asks on the same askable set, needs no "
        "unshipped candidate, changes no stored ARC or solver tally, family, "
        "operator, chain, gate, hold or iron catch test, and keeps the stored "
        "blocks")
    assert d["candidates"] == 7
    assert d["shipped"] == ["count_probe_ordering"]
    assert d["not_shipped"] == [
        "local_rule_3x3", "local_rule_ask", "local_rule_small",
        "frame_ask", "invariant_refute", "ask_coverage"]
    dec = d["decisions"]
    cp = dec["count_probe_ordering"]
    assert cp["decision"] == "shipped"
    assert (cp["right"], cp["wrong"], cp["refused"], cp["asks"]) == (
        147, 0, 0, 149)
    assert (cp["legacy_right"], cp["legacy_wrong"], cp["legacy_refused"],
            cp["legacy_asks"]) == (137, 0, 10, 151)
    assert cp["by_demos"]["2"] == {
        "queries": 94, "right": 94, "wrong": 0, "refused": 0, "asks": 96}
    assert cp["by_demos"]["3"] == {
        "queries": 34, "right": 34, "wrong": 0, "refused": 0, "asks": 34}
    assert cp["by_demos"]["4"] == {
        "queries": 19, "right": 19, "wrong": 0, "refused": 0, "asks": 19}
    assert cp["ask_histogram"] == {"1": 145, "2": 2}
    assert [(r["family"], r["demos"], r["query"]) for r in cp["two_ask"]] == [
        ("count_bar", 2, 8), ("count_bar", 2, 27)]
    assert cp["coverage"] == {
        "of": 1350,
        "before": {"right": 1183, "wrong": 0, "refused": 167},
        "after": {"right": 1330, "wrong": 0, "refused": 20}}
    assert cp["set_1080"] == {
        "queries": 122,
        "shipped": {"right": 122, "wrong": 0, "refused": 0, "asks": 122},
        "legacy": {"right": 122, "wrong": 0, "refused": 0, "asks": 123}}
    assert cp["cost_bound"] == {
        "candidates_per_ask_max": 26,
        "candidates_per_query_max": 78,
        "legacy_candidates_per_ask_max": 23,
        "legacy_candidates_per_query_max": 69}
    assert cp["matches_count_bar_ask_old"] is True
    assert cp["matches_count_bar_ask_new"] is True
    fixed = {(r["family"], r["seed"]): r for r in cp["fixed"]}
    assert fixed[("mirror_h", 2001)]["input"] == "100/000"
    assert fixed[("mirror_h", 2001)]["legacy_input"] == "100/000"
    assert fixed[("mirror_h", 2001)]["asks"] == ["100/000"]
    assert fixed[("mirror_h", 2024)]["input"] == "120/000"
    assert fixed[("mirror_h", 2024)]["asks"] == ["120/000"]
    assert fixed[("mirror_h", 2024)]["legacy_input"] == "100/000"
    assert fixed[("mirror_h", 2024)]["legacy_asks"] == [
        "100/000", "120/000"]
    assert fixed[("mirror_h", 2024)]["grade"] == "right"
    assert fixed[("recolour_by_size", 2023)]["input"] == "990/000/009"
    assert fixed[("recolour_by_size", 2023)]["asks"] == ["990/000/009"]
    assert fixed[("recolour_by_size", 2023)]["legacy_input"] == _BAR9
    assert fixed[("recolour_by_size", 2023)]["legacy_asks"] == [_BAR9]
    assert fixed[("recolour_by_size", 2023)]["grade"] == "right"
    assert fixed[("recolour_by_size", 2000)]["input"] == _READING
    assert fixed[("recolour_by_size", 2000)]["legacy_input"] == _READING
    assert fixed[("recolour_by_size", 2000)]["asks"] == [_READING]
    assert all(r["matches_count_ask_choice"] is True
               for r in cp["fixed"])
    controls = cp["controls"]
    assert controls["default_choice_count_bar_2_1"] == "303/000/000"
    assert controls["legacy_choice_count_bar_2_1"] == (
        "10000/00303/00000/00000/00000/00000")
    assert controls["default_loop_count_bar_2_1"] == {
        "status": "answered", "grade": "right", "asks": 1,
        "input": "303/000/000", "reply": "33"}
    assert controls["max_asks_zero"] == {
        "status": "ambiguous", "asks": 0, "survivors": 99}
    assert controls["no_output"] == {
        "status": "unsolved", "asks": 1, "demonstrations": 2}
    assert controls["fallback_false_recolour_2023"] == "990/000/009"
    assert controls["legacy_fallback_false_recolour_2023"] is None

    assert dec["local_rule_3x3"]["decision"] == "not_shipped"
    assert dec["local_rule_3x3"]["arc_fits"] == 1
    assert dec["local_rule_3x3"]["arc_right"] == 10
    assert dec["local_rule_3x3"]["arc_wrong"] == 0
    assert dec["local_rule_3x3"]["synthetic_in"] == {
        "queries": 1350, "right": 1152, "wrong": 0, "refused": 198}
    assert dec["local_rule_ask"]["decision"] == "not_shipped"
    assert (dec["local_rule_ask"]["queries"],
            dec["local_rule_ask"]["unread"],
            dec["local_rule_ask"]["right"],
            dec["local_rule_ask"]["wrong"],
            dec["local_rule_ask"]["refused"],
            dec["local_rule_ask"]["asks"]) == (1800, 32, 25, 0, 7, 54)
    assert dec["local_rule_ask"]["stage_local"] == {
        "right": 5, "asks": 10}
    assert dec["local_rule_small"]["decision"] == "not_shipped"
    assert dec["local_rule_small"]["arc_fits"] == 0
    assert dec["local_rule_small"]["synthetic_in"] == {
        "queries": 1350, "right": 1172, "wrong": 0, "refused": 178}
    own = dec["local_rule_small"]["own"]
    assert (own["fits"], own["right"], own["wrong"], own["unread"]) == (
        20, 5, 11, 4)
    assert dec["frame_ask"]["decision"] == "not_shipped"
    assert (dec["frame_ask"]["queries"], dec["frame_ask"]["right"],
            dec["frame_ask"]["wrong"], dec["frame_ask"]["asks"],
            dec["frame_ask"]["frame_asks"]) == (7, 7, 0, 29, 3)
    assert dec["invariant_refute"]["decision"] == "not_shipped"
    assert dec["invariant_refute"]["prior_decision"] == "not_shipped"
    assert dec["invariant_refute"]["refined_in"] == {
        "right": 1183, "wrong": 0, "refused": 167}
    assert dec["invariant_refute"]["refined_out"] == {
        "right": 0, "wrong": 1, "refused": 449}
    assert dec["ask_coverage"]["decision"] == "not_shipped"
    assert (dec["ask_coverage"]["queries"], dec["ask_coverage"]["right"],
            dec["ask_coverage"]["wrong"], dec["ask_coverage"]["asks"]) == (
        147, 137, 0, 156)
    assert dec["ask_coverage"]["stage_shipped"] == {
        "max_asks": 3, "right": 137, "wrong": 0, "refused": 10,
        "asks": 151}
    assert dec["ask_coverage"]["coverage"] == {
        "of": 1350,
        "before": {"right": 1183, "wrong": 0, "refused": 167},
        "after": {"right": 1320, "wrong": 0, "refused": 30}}
    ctrl = d["controls"]
    assert ctrl["fitted_families"] == 9
    assert ctrl["operators"] == 35 and ctrl["chain_steps"] == 11
    assert ctrl["candidate_fitted_out"] is True
    assert ctrl["candidate_small_out"] is True
    assert ctrl["arc"] == {"right": 10, "wrong": 0, "refused": 40}
    assert ctrl["marks"] == {"met": 11, "taken": 12, "missed": ["L"]}

    assert ci.CANDIDATE_FITTED not in ci.FITTED
    assert ci.CANDIDATE_SMALL not in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9 and len(ci.operators()) == 35
    assert len(ci.chain_steps()) == 11
    pairs, (qx, qy), rule = cis.task_with_rule("count_bar", 2001, 2)
    choice = ci.ask_choice(pairs, qx)
    assert choice == ci.count_ask_choice(pairs, qx)
    assert ci.grid_text(choice["input"]) == "303/000/000"
    legacy = ci.ask_choice(pairs, qx, count_probes=False)
    assert ci.grid_text(legacy["input"]) == (
        "10000/00303/00000/00000/00000/00000")
    loop = ci.ask_loop(pairs, qx, rule, max_asks=3)
    assert loop["status"] == "answered" and loop["answer"] == qy
    assert len(loop["asks"]) == 1 and loop["asks"][0]["input"] == "303/000/000"
    assert loop["asks"][0]["reply"] == "33"
    oldloop = ci.ask_loop(pairs, qx, rule, max_asks=3, count_probes=False)
    assert oldloop["status"] == "unsolved" and len(oldloop["asks"]) == 1
    loop0 = ci.ask_loop(pairs, qx, rule, max_asks=0)
    assert loop0["status"] == "ambiguous" and loop0["asks"] == []
    loopn = ci.ask_loop(pairs, qx, lambda g: None, max_asks=3)
    assert loopn["status"] == "unsolved" and len(loopn["asks"]) == 1
    assert loopn["demonstrations"] == 2

    b = report["count_bar_ask"]
    assert b["old"] == {"right": 137, "wrong": 0, "refused": 10,
                        "asks": 151, "ask_histogram": {"1": 143, "2": 4}}
    assert b["new"]["right"] == 147 and b["new"]["asks"] == 149
    assert b["coverage"] == cp["coverage"]
    assert report["ask_coverage"]["right"] == 137
    assert report["local_rule_candidate"]["synthetic"]["in"] == {
        "queries": 1350, "right": 1152, "wrong": 0, "refused": 198}
    assert report["local_rule_small"]["synthetic"]["in"] == {
        "queries": 1350, "right": 1172, "wrong": 0, "refused": 178}
    assert report["frame_ask"]["asks"] == 29
    assert report["invariant_refute"]["decision"] == "not_shipped"
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]


def test_governed_refusals_measure_the_20_governed_refusals_phase_504():
    assert "CANDIDATE_HALF" in ci.__all__
    assert "governed_probe_pool" in ci.__all__
    assert "governed_ask_choice" in ci.__all__
    assert "governed_ask_loop" in ci.__all__
    assert "governed_refusals" in cis.__all__
    assert ci.CANDIDATE_HALF.name == "half_logic_zero"
    assert ci.CANDIDATE_HALF in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9 and len(ci.operators()) == 35
    assert len(ci.chain_steps()) == 11

    report = cis.current()
    assert report is not None
    d = report["governed_refusals"]
    assert d["shipped"] is False
    assert (d["candidate"], d["fitted"], d["operators"],
            d["chain_steps"]) == ("half_logic_zero", 9, 35, 11)
    g = d["governed"]
    assert (g["queries"], g["untested"], g["unsolved"]) == (20, 15, 5)
    assert g["by_family"] == {
        "colour_map": {"untested": 4, "unsolved": 0},
        "recolour_by_size": {"untested": 10, "unsolved": 0},
        "half_logic": {"untested": 1, "unsolved": 5}}
    expected_rows = {
        ("colour_map", 2, 5), ("colour_map", 2, 7),
        ("colour_map", 2, 20), ("colour_map", 2, 21),
        ("recolour_by_size", 2, 1), ("recolour_by_size", 2, 5),
        ("recolour_by_size", 2, 8), ("recolour_by_size", 2, 10),
        ("recolour_by_size", 2, 12), ("recolour_by_size", 2, 15),
        ("recolour_by_size", 2, 18), ("recolour_by_size", 2, 19),
        ("recolour_by_size", 2, 22), ("recolour_by_size", 2, 24),
        ("half_logic", 2, 25),
        ("half_logic", 2, 7), ("half_logic", 2, 10),
        ("half_logic", 3, 7), ("half_logic", 3, 22),
        ("half_logic", 4, 29)}
    grew = {(r["family"], r["demos"], r["query"]): r
            for r in g["rows"]}
    assert set(grew) == expected_rows
    assert all(len(r["survivors"]) >= 1 for r in grew.values()
               if r["status"] == "untested")

    c = d["candidate_only"]
    assert c["on_governed"] == {
        "queries": 20, "right": 5, "wrong": 0, "refused": 15, "asks": 0}
    assert c["on_untested"] == {
        "queries": 15, "right": 0, "wrong": 0, "refused": 15, "asks": 0}
    assert (c["on_unsolved"]["queries"], c["on_unsolved"]["right"],
            c["on_unsolved"]["wrong"], c["on_unsolved"]["refused"]) == (
        5, 5, 0, 0)
    assert all(r["survivors"] == ["half_logic_zero"]
               and r["tested"] == ["half_logic_zero"]
               for r in c["on_unsolved"]["rows"])
    assert c["in_vocab"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert c["outside"] == {
        "queries": 450, "right": 0, "wrong": 0, "refused": 450}
    assert c["arc"] == {
        "queries": 50, "right": 10, "wrong": 0, "refused": 40}
    assert c["changed_rows"] == 5

    p = d["probe_only"]
    assert p["on_governed"] == {
        "queries": 20, "right": 15, "wrong": 0, "refused": 5, "asks": 15}
    assert p["on_untested"] == {
        "queries": 15, "right": 15, "wrong": 0, "refused": 0, "asks": 15}
    assert p["on_unsolved"] == {
        "queries": 5, "right": 0, "wrong": 0, "refused": 5, "asks": 0}
    assert p["in_vocab"] == {
        "queries": 1350, "right": 1198, "wrong": 0, "refused": 152,
        "asks": 15}
    assert p["outside"] == {
        "queries": 450, "right": 0, "wrong": 0, "refused": 450,
        "asks": 90}
    assert len(p["rows"]) == 20
    prow = {(r["family"], r["demos"], r["query"]): r
            for r in p["rows"]}
    assert prow[("colour_map", 2, 5)]["probes"] == [{
        "input": "08/07", "reply": "94/98", "before": 1, "after": 1,
        "status": "answered"}]
    assert all(len(r["probes"]) == 1 for r in prow.values()
               if r["start_status"] == "untested")
    assert all(r["status"] == "unsolved" and r["grade"] == "refused"
               and r["probes"] == []
               for r in prow.values()
               if r["start_status"] == "unsolved")

    comb = d["combined"]
    og = comb["on_governed"]
    assert {k: og[k] for k in ("queries", "right", "wrong", "refused",
                               "asks")} == {
        "queries": 20, "right": 20, "wrong": 0, "refused": 0,
        "asks": 15}
    assert len(og["rows"]) == 20
    hist = {}
    for r in og["rows"]:
        hist[str(r["asks"])] = hist.get(str(r["asks"]), 0) + 1
    assert hist == {"0": 5, "1": 15}
    crow = {(r["family"], r["demos"], r["query"]): r
            for r in og["rows"]}
    assert crow[("colour_map", 2, 5)]["probes"][0]["input"] == "08/07"
    assert crow[("colour_map", 2, 5)]["probes"][0]["reply"] == "94/98"
    assert crow[("half_logic", 2, 7)]["start_status"] == "unsolved"
    assert crow[("half_logic", 2, 7)]["asks"] == 0
    assert crow[("half_logic", 2, 7)]["grade"] == "right"
    assert crow[("half_logic", 2, 25)]["probes"][0]["input"] == (
        "0005202/0405202/0005222")
    assert crow[("half_logic", 2, 25)]["probes"][0]["reply"] == (
        "000/010/000")
    assert all(r["grade"] == "right" for r in og["rows"])
    assert comb["in_vocab"] == {
        "queries": 1350, "right": 1203, "wrong": 0, "refused": 147,
        "asks": 15}
    assert comb["outside"] == {
        "queries": 450, "right": 0, "wrong": 0, "refused": 450,
        "asks": 90}
    assert comb["arc"] == {
        "queries": 50, "right": 10, "wrong": 0, "refused": 40,
        "probes": 0}

    ctrl = d["controls"]
    assert ctrl["first_probe"] == {
        "family": "colour_map", "demos": 2, "query": 5,
        "choice": {"input": "08/07", "survivors": 1, "reads": 1},
        "input": "08/07", "reply": "94/98", "status": "answered",
        "asks": 1}
    assert ctrl["half_logic_2_25"] == {
        "survivors": ["half_logic_lr", "half_logic_zero"],
        "start_status": "untested",
        "choice": {"input": "0005202/0405202/0005222",
                   "survivors": 2, "reads": 2},
        "reply": "000/010/000"}
    assert ctrl["max_asks_0"] == {
        "status": "untested", "asks": 0, "no_input": False}
    assert ctrl["no_output"] == {
        "status": "unsolved", "asks": 1, "reply": None,
        "demonstrations": 2}
    assert ctrl["default_ask_loop"] == {
        "right": 0, "wrong": 0, "refused": 20, "asks": 0}
    assert ctrl["shipped_in_vocab"] == {
        "right": 1183, "wrong": 0, "refused": 167}
    assert ctrl["shipped_outside"] == {
        "right": 0, "wrong": 0, "refused": 450}
    assert ctrl["shipped_arc"] == {
        "right": 10, "wrong": 0, "refused": 40}
    math = ctrl["candidate_math"]
    assert math["names"] == [f.name for f in ci.FITTED_LEGACY]
    assert math["keys"] == [[False, False], [False, True],
                            [True, False], [True, True]]
    assert math["even_split"] is False
    assert math["nonuniform_split"] is False
    assert math["missing_unread"] == "half cells (False, True)"

    pairs, (qx, qy), rule = cis.task_with_rule("colour_map", 2005, 2)
    choice = ci.governed_ask_choice(pairs, qx)
    assert choice == {"input": ci.parse_grid("08/07"), "survivors": 1,
                      "reads": 1}
    assert choice["input"] in ci.governed_probe_pool(pairs, qx)
    loop = ci.governed_ask_loop(pairs, qx, rule)
    assert loop["status"] == "answered" and loop["answer"] == qy
    assert loop["tested"] == ["colour_map"]
    assert len(loop["asks"]) == 1 and loop["demonstrations"] == 3
    loop0 = ci.governed_ask_loop(pairs, qx, rule, max_asks=0)
    assert loop0["status"] == "untested" and loop0["asks"] == []
    assert loop0["no_input"] is False
    loopn = ci.governed_ask_loop(pairs, qx, lambda g: None)
    assert loopn["status"] == "unsolved" and len(loopn["asks"]) == 1
    assert loopn["asks"][0]["reply"] is None
    assert loopn["demonstrations"] == 2

    hp, (hqx, hqy), hrule = cis.task_with_rule("half_logic", 2007, 2)
    table = ci.CANDIDATE_HALF.fit(hp, ci.background(hp, hqx))
    assert table is not None and len(table) == 4
    out, unread = ci.CANDIDATE_HALF.apply(table, hqx,
                                          ci.background(hp, hqx))
    assert out == hqy and unread == []
    assert ci.CANDIDATE_HALF.fit(
        [(((1, 0), (0, 1)), ((1, 0), (0, 1)))], 0) is None
    assert ci.CANDIDATE_HALF.fit(
        [(((1, 0, 2), (0, 1, 2)), ((1, 2), (0, 2)))], 0) is None
    assert ci.CANDIDATE_HALF.fit([(((1, 0, 2),), ((1, 0),))], 0) is None
    hp25, (hqx25, _hqy25), _hrule25 = cis.task_with_rule(
        "half_logic", 2025, 2)
    reading = ci.read_task(hp25, hqx25,
                           fitted=ci.FITTED_LEGACY + (ci.CANDIDATE_HALF,))
    assert ci.verdict(reading)["survivors"] == [
        "half_logic_lr", "half_logic_zero"]
    choice25 = ci.governed_ask_choice(
        hp25, hqx25, reading=reading,
        fitted=ci.FITTED_LEGACY + (ci.CANDIDATE_HALF,))
    assert choice25 == {"input": ci.parse_grid(
        "0005202/0405202/0005222"), "survivors": 2, "reads": 2}

    assert report["shipping_decision"]["shipped"] == [
        "count_probe_ordering"]
    assert report["count_bar_ask"]["new"]["right"] == 147
    assert report["ask_coverage"]["right"] == 137
    assert report["invariant_refute"]["decision"] == "not_shipped"
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]


def test_governed_shipping_ships_both_phase_505():
    assert "FITTED_LEGACY" in ci.__all__
    assert "governed_shipping" in cis.__all__
    assert ci.CANDIDATE_HALF.name == "half_logic_zero"
    assert ci.CANDIDATE_HALF in ci.FITTED
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9
    assert ci.CANDIDATE_FITTED not in ci.FITTED
    assert ci.CANDIDATE_SMALL not in ci.FITTED
    assert len(ci.operators()) == 35 and len(ci.chain_steps()) == 11

    report = cis.current()
    assert report is not None
    d = report["governed_shipping"]
    assert d["taken"] == "2026-12-24" and d["candidates"] == 2
    assert d["shipped"] == ["half_logic_zero", "readable_fitted_probe"]
    assert d["not_shipped"] == []
    assert d["rule"]

    dec = d["decisions"]
    h = dec["half_logic_zero"]
    assert h["decision"] == "shipped" and h["family"] == "half_logic_zero"
    assert h["fitted_families"] == {"legacy": 9, "shipped": 10}
    assert h["governed"] == {"unsolved_queries": 5, "unsolved_right": 5,
                           "untested_queries": 15, "untested_right": 0,
                           "asks": 0}
    assert h["changed_rows"] == 5
    assert h["in_vocab"]["legacy"] == {
        "queries": 1350, "right": 1183, "wrong": 0, "refused": 167}
    assert h["in_vocab"]["shipped"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    out450 = {"queries": 450, "right": 0, "wrong": 0, "refused": 450}
    arc50 = {"queries": 50, "right": 10, "wrong": 0, "refused": 40}
    assert h["outside"] == {"legacy": out450, "shipped": out450}
    assert h["arc"] == {"legacy": arc50, "shipped": arc50}

    p = dec["readable_fitted_probe"]
    assert p["decision"] == "shipped"
    assert p["needs_candidate"] == "half_logic_zero"
    assert p["on_governed_untested"] == {
        "queries": 15, "right": 15, "wrong": 0, "refused": 0, "asks": 15}
    assert p["on_governed_unsolved"] == {
        "queries": 5, "right": 5, "wrong": 0, "refused": 0, "asks": 0}
    assert p["full_ask_in"] == {
        "queries": 1350, "right": 1350, "wrong": 0, "refused": 0,
        "asks": 164}
    assert p["full_ask_out"] == {
        "queries": 450, "right": 0, "wrong": 0, "refused": 450,
        "asks": 91}

    sr = d["shipped_read"]
    assert (sr["fitted_families"], sr["fitted_legacy"],
            sr["operators"], sr["chain_steps"]) == (10, 9, 35, 11)
    assert sr["in_vocab"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert sr["outside"] == out450
    assert sr["by_demos"] == {
        "2": {"queries": 450, "right": 341, "wrong": 0, "refused": 109},
        "3": {"queries": 450, "right": 416, "wrong": 0, "refused": 34},
        "4": {"queries": 450, "right": 431, "wrong": 0, "refused": 19}}
    assert sr["statuses"] == {"answered": 1188, "ambiguous": 124,
                             "unread": 24, "untested": 105,
                             "unsolved": 359}
    assert sr["span_rule"] == {"prevented": 90, "cost": 15}
    assert sr["invariant"] == {"skipped": 641704, "changed": 0}
    assert sr["first_take_wrong"] == 2
    assert sr["chain"] == {"queries": 539, "tried": 324038,
                           "bounded": 0, "skipped": 270,
                           "max_states": 64, "survivors": 180}
    assert sr["no_span_rule"] == {
        "in": {"queries": 1350, "refused": 147, "right": 1203,
               "wrong": 0},
        "out": {"queries": 450, "refused": 360, "right": 0,
                "wrong": 90}}
    assert sr["first_take"] == {
        "in": {"queries": 1350, "refused": 153, "right": 1195,
               "wrong": 2},
        "out": {"queries": 450, "refused": 450, "right": 0,
                "wrong": 0}}
    assert sr["eager"] == {
        "in": {"queries": 1350, "refused": 12, "right": 1319,
               "wrong": 19},
        "out": {"queries": 450, "refused": 359, "right": 0,
                "wrong": 91}}
    assert sr["full_ask_in"]["ask_histogram"] == {"1": 160, "2": 2}
    assert sr["full_ask_out"]["ask_histogram"] == {"1": 91}
    assert sr["askable_147"] == {
        "queries": 147, "right": 147, "wrong": 0, "refused": 0,
        "asks": 149}
    assert {(r["family"], r["demos"], r["query"])
            for r in sr["two_ask"]} == {("count_bar", 2, 8),
                                        ("count_bar", 2, 27)}
    assert sr["legacy_505"]["fitted_families"] == 9
    assert sr["legacy_505"]["in_vocab"] == {
        "right": 1183, "wrong": 0, "refused": 167}
    assert sr["legacy_505"]["outside"] == {
        "right": 0, "wrong": 0, "refused": 450}
    assert sr["legacy_505"]["askable_147"] == sr["askable_147"]
    assert sr["legacy_505"]["on_governed_20"] == {
        "right": 0, "wrong": 0, "refused": 20, "asks": 0}
    assert sr["arc"] == arc50
    assert sr["old_blocks_unchanged"] is True
    assert sr["report_marks"] == {"met": 11, "taken": 12,
                                 "missed": ["L"]}

    ctrl = d["controls"]
    assert ctrl["colour_map_2_5"] == {
        "status": "untested",
        "choice": {"input": "08/07", "survivors": 1, "reads": 1},
        "separates": False, "governed": True, "grade": "right",
        "asks": 1, "input": "08/07", "reply": "94/98"}
    assert ctrl["half_logic_2_7"] == {
        "status": "answered", "tested": ["half_logic_zero"],
        "grade": "right", "asks": 0}
    assert ctrl["half_logic_2_25"] == {
        "survivors": ["half_logic_lr", "half_logic_zero"],
        "status": "untested",
        "choice": {"input": "0005202/0405202/0005222",
                   "survivors": 2, "reads": 2},
        "separates": False, "governed": True, "grade": "right",
        "asks": 1, "input": "0005202/0405202/0005222",
        "reply": "000/010/000"}
    assert ctrl["max_asks_0"] == {
        "status": "untested", "asks": 0, "no_input": False}
    assert ctrl["no_output"] == {
        "status": "unsolved", "asks": 1, "reply": None,
        "demonstrations": 2}
    assert ctrl["default_solver_in"] == {
        "right": 1188, "wrong": 0, "refused": 162}
    assert ctrl["legacy_solver_in"] == {
        "right": 1183, "wrong": 0, "refused": 167}
    assert ctrl["default_solver_out"] == {
        "right": 0, "wrong": 0, "refused": 450}
    assert ctrl["default_arc"] == {
        "right": 10, "wrong": 0, "refused": 40}
    assert ctrl["candidate_half_in_fitted"] is True
    assert ctrl["candidate_fitted_out"] is True
    assert ctrl["candidate_small_out"] is True
    assert ctrl["operators"] == 35 and ctrl["chain_steps"] == 11
    assert ctrl["tool_untested"] == {
        "family": "colour_map", "demos": 2, "query": 5,
        "status": "untested", "ask": "08/07",
        "ask_separates": False, "names_input": True}
    assert ctrl["question_record_untested"] == {
        "kind": "colour_grid", "separates": False, "input": "08/07",
        "mode": "read"}

    # live small controls on the shipped interface
    pairs, (qx, qy), rule = cis.task_with_rule("colour_map", 2005, 2)
    reading = ci.read_task(pairs, qx)
    assert ci.verdict(reading)["status"] == "untested"
    choice = ci.ask_choice(pairs, qx, reading)
    assert choice == {
        "input": ci.parse_grid("08/07"), "survivors": 1, "reads": 1,
        "separates": False, "splits": 0, "hits": 0,
        "decides": False, "governed": True}
    sentence, same = ci.ask_text(pairs, qx, reading)
    assert same == choice
    assert sentence.startswith("to read it, give the output for 08/07")
    loop = ci.ask_loop(pairs, qx, rule, max_asks=3)
    assert loop["status"] == "answered" and loop["answer"] == qy
    assert len(loop["asks"]) == 1
    assert loop["asks"][0]["input"] == "08/07"
    assert loop["asks"][0]["reply"] == "94/98"
    assert loop["asks"][0]["separates"] is False
    h7p, (h7q, h7y), h7r = cis.task_with_rule("half_logic", 2007, 2)
    h7 = ci.ask_loop(h7p, h7q, h7r, max_asks=3)
    assert h7["status"] == "answered" and h7["answer"] == h7y
    assert h7["asks"] == []
    h25p, (h25q, h25y), h25r = cis.task_with_rule("half_logic", 2025, 2)
    h25 = ci.ask_loop(h25p, h25q, h25r, max_asks=3)
    assert h25["status"] == "answered" and h25["answer"] == h25y
    assert len(h25["asks"]) == 1
    assert h25["asks"][0]["input"] == "0005202/0405202/0005222"
    assert h25["asks"][0]["reply"] == "000/010/000"

    # the stored §18–§27 blocks keep their legacy controls
    assert report["shipping_decision"]["controls"]["fitted_families"] == 9
    assert report["governed_refusals"]["fitted"] == 9
    assert report["governed_refusals"]["shipped"] is False
    assert report["governed_refusals"]["controls"]["default_ask_loop"] == {
        "right": 0, "wrong": 0, "refused": 20, "asks": 0}
    assert report["shipping_decision"]["shipped_ask"]["right"] == 147
    assert report["count_bar_ask"]["new"]["right"] == 147
    assert report["local_rule_candidate"]["synthetic"]["in"] == {
        "queries": 1350, "right": 1152, "wrong": 0, "refused": 198}
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]


def test_outside_candidates_measure_shift_and_carry_phase_506():
    """Phase 506 (`COLOUR_INDUCTION_STUDY.md` §29): the two candidate
    families `CANDIDATE_SHIFT` (`shift_right`) and `CANDIDATE_CARRY`
    (`carry_right`) are measured on the 1,800 synthetic queries, the 450
    outside queries and the 50 seen stored ARC tasks, alone as `FITTED +
    candidate`; nothing is shipped and the old blocks stay unchanged."""
    assert ci.CANDIDATE_SHIFT.name == "shift_right"
    assert ci.CANDIDATE_CARRY.name == "carry_right"
    assert all(f.name not in ("shift_right", "carry_right") for f in ci.FITTED)
    assert len(ci.FITTED) == 10 and len(ci.FITTED_LEGACY) == 9
    assert len(ci.operators()) == 35 and len(ci.chain_steps()) == 11
    assert ci.grid_text(ci.shift_right(((1, 2, 0), (0, 3, 4)), 0)) == "012/003"
    assert ci.grid_text(
        ci.carry_right(((0, 2, 0, 2), (3, 0, 0, 0)), 0)) == "0222/3333"

    # fixed rows: shipped refusal or answer, and the candidate's reading
    for fam, seed, cand, before, after, survivor in (
        ("translate_right", 2000, ci.CANDIDATE_SHIFT,
         "unsolved", "answered", "shift_right"),
        ("translate_right", 2007, ci.CANDIDATE_SHIFT,
         "ambiguous", "ambiguous", "shift_right"),
        ("extend_right", 2000, ci.CANDIDATE_CARRY,
         "unsolved", "answered", "carry_right"),
        ("enclosed_fill", 2017, ci.CANDIDATE_CARRY,
         "answered", "ambiguous", "carry_right"),
    ):
        pairs, (qx, qy) = cis.task(fam, seed, 2)
        rb = ci.verdict(ci.read_task(pairs, qx, fitted=ci.FITTED))
        rc = ci.verdict(ci.read_task(pairs, qx, fitted=ci.FITTED + (cand,)))
        assert rb["status"] == before, (fam, seed)
        assert rc["status"] == after, (fam, seed)
        assert survivor in rc.get("survivors", []), (fam, seed)
    pairs, (qx, qy) = cis.task("translate_right", 2000, 2)
    rc = ci.verdict(ci.read_task(pairs, qx,
                                 fitted=ci.FITTED + (ci.CANDIDATE_SHIFT,)))
    assert rc["answer"] == qy
    pairs, (qx, qy) = cis.task("extend_right", 2000, 2)
    rc = ci.verdict(ci.read_task(pairs, qx,
                                 fitted=ci.FITTED + (ci.CANDIDATE_CARRY,)))
    assert rc["answer"] == qy

    report = cis.measurements()
    assert report is not None
    oc = report["outside_candidates"]
    assert oc["taken"] == "2026-12-30"
    assert oc["candidates"] == 2 and oc["shipped"] == []
    assert oc["not_shipped"] == ["shift_right", "carry_right"]
    assert oc["fitted_families"] == 10 and oc["fitted_legacy"] == 9
    assert oc["operators"] == 35 and oc["chain_steps"] == 11
    assert oc["base"]["in_vocab"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert oc["base"]["outside"] == {
        "queries": 450, "right": 0, "wrong": 0, "refused": 450}
    assert oc["base"]["arc"] == {
        "tasks": 50, "right": 10, "wrong": 0, "refused": 40}

    sh = oc["decisions"]["shift_right"]
    assert sh["shipped"] is False
    assert sh["in_vocab"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert sh["outside"] == {
        "queries": 450, "right": 89, "wrong": 0, "refused": 361}
    assert sh["outside_by_family"]["translate_right"] == {
        "queries": 90, "right": 89, "wrong": 0, "refused": 1}
    assert sh["outside_by_family"]["extend_right"] == {
        "queries": 90, "right": 0, "wrong": 0, "refused": 90}
    assert sh["no_span_rule"]["in"] == {
        "queries": 1350, "right": 1203, "wrong": 0, "refused": 147}
    assert sh["no_span_rule"]["out"] == {
        "queries": 450, "right": 89, "wrong": 90, "refused": 271}
    assert sh["changed_rows_count"] == 89
    assert len(sh["changed_rows"]) == 89
    assert sh["arc"] == {
        "tasks": 50, "right": 10, "wrong": 0, "refused": 40, "changed": []}

    ca = oc["decisions"]["carry_right"]
    assert ca["shipped"] is False
    assert ca["in_vocab"] == {
        "queries": 1350, "right": 1187, "wrong": 0, "refused": 163}
    assert ca["outside"] == {
        "queries": 450, "right": 90, "wrong": 0, "refused": 360}
    assert ca["outside_by_family"]["extend_right"] == {
        "queries": 90, "right": 90, "wrong": 0, "refused": 0}
    assert ca["outside_by_family"]["translate_right"] == {
        "queries": 90, "right": 0, "wrong": 0, "refused": 90}
    assert ca["changed_rows_count"] == 91
    assert len(ca["changed_rows"]) == 91
    conflict = [r for r in ca["changed_rows"] if r["family"] == "enclosed_fill"]
    assert len(conflict) == 1
    assert conflict[0]["demos"] == 2 and conflict[0]["query"] == 17
    assert conflict[0]["seed"] == 2017
    assert conflict[0]["before"] == "answered"
    assert conflict[0]["after"] == "ambiguous"
    assert sorted(conflict[0]["survivors"]) == [
        "carry_right", "enclosed_fill", "enclosed_fill_by_size"]
    assert ca["arc"] == {
        "tasks": 50, "right": 10, "wrong": 0, "refused": 40, "changed": []}

    ctrl = oc["controls"]
    assert ctrl["rules"] == {
        "shift_right_120/034": "012/003",
        "carry_right_0202/3000": "0222/3333"}
    fixed = ctrl["fixed_tasks"]
    assert fixed["translate_right_2000"]["shipped"] == "unsolved"
    assert fixed["translate_right_2000"]["candidate"] == "answered"
    assert fixed["translate_right_2000"]["grade"] == "right"
    assert fixed["translate_right_2007"]["shipped"] == "ambiguous"
    assert fixed["translate_right_2007"]["candidate"] == "ambiguous"
    assert fixed["extend_right_2000"]["shipped"] == "unsolved"
    assert fixed["extend_right_2000"]["candidate"] == "answered"
    assert fixed["extend_right_2000"]["grade"] == "right"
    assert fixed["enclosed_fill_2017"]["shipped"] == "answered"
    assert fixed["enclosed_fill_2017"]["candidate"] == "ambiguous"
    fit = ctrl["fit"]
    assert fit == {
        "shift_right_fits": True, "shift_right_loo": True,
        "carry_right_fits": True, "carry_right_loo": True,
        "shift_refuses_mismatch": True,
        "carry_refuses_mismatch": True}
    inv = ctrl["inventory"]
    assert inv["fitted_families"] == 10 and inv["fitted_legacy"] == 9
    assert inv["operators"] == 35 and inv["chain_steps"] == 11
    assert inv["shift_right_in_fitted"] is False
    assert inv["carry_right_in_fitted"] is False
    assert inv["half_logic_zero_in_fitted"] is True

    # the shipped tallies and older blocks are unchanged
    assert report["synthetic"]["totals"]["shipped"]["in"] == {
        "queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert report["synthetic"]["totals"]["shipped"]["out"] == {
        "queries": 450, "right": 0, "wrong": 0, "refused": 450}
    assert report["governed_shipping"]["shipped"] == [
        "half_logic_zero", "readable_fitted_probe"]
    assert report["met"] == 11 and report["taken"] == 12
    assert sorted(k for k, v in report["marks"].items() if not v) == ["L"]
