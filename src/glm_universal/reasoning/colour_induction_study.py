"""``glm_universal.reasoning.colour_induction_study`` -- the marks of part A
of ``studies/COLOUR_INDUCTION_STUDY.md`` (Phase 178): ``tool induce`` on
colour grids whose shape may change, and ``tool arc`` on the stored ARC
tasks.

*Created 22 October 2026.*

*Last altered 24 December 2026 (Phase 505: ``governed_shipping`` applies the declared rule of ``COLOUR_INDUCTION_STUDY.md`` §28 to the two candidates of §27 and records that both ship — ``FITTED`` grows to 10 families with ``half_logic_zero`` and ``ask_choice``/``ask_text``/``ask_loop`` gain the ``governed_probes=True`` readable fitted probe path; the historical blocks of §18–§27 pass ``FITTED_LEGACY`` and ``governed_probes=False`` so their stored figures and all old blocks stay unchanged).*

*Last altered 30 December 2026 (Phase 506: ``outside_candidates`` measures the
candidate families ``CANDIDATE_SHIFT`` and ``CANDIDATE_CARRY`` of
``COLOUR_INDUCTION_STUDY.md`` §29 against the outside-of-vocabulary set
``translate_right`` and ``extend_right``, alone with ``FITTED``, with the ARC
controls, fixed rows and no-span controls; measured and not shipped, so the
shipped tallies and the §18–§28 blocks stay unchanged).*

*Last altered 24 December 2026 (Phase 504: ``governed_refusals`` measures the 20 governed in-vocabulary refusals of ``COLOUR_INDUCTION_STUDY.md`` §27 — 15 ``untested`` and 5 ``unsolved`` — under the candidate family ``CANDIDATE_HALF`` (``half_logic_zero``) and the readable fitted probe loop, alone and together; measured and not shipped, so the shipped tallies and the §18–§26 blocks are unchanged).*

*Last altered 24 December 2026 (Phase 503: ``shipping_decision`` applies the declared shipping rule of ``COLOUR_INDUCTION_STUDY.md`` §26 to the seven measured candidates of §18–§25 and records the decision in the stored report; the count-probe ordering of §25 ships as the default of ``ask_choice``, ``ask_text`` and ``ask_loop``, the other six stay out, and the historical blocks call ``count_probes=False`` so their figures stay as Phase 502 recorded them).*

*Last altered 23 December 2026 (Phase 500: ``invariant_refute`` measures the demonstration-invariant test of ``COLOUR_INDUCTION_STUDY.md`` §23 — removing a fully read survivor whose output on the query breaks shape, colour counts or no new colour kept by every demonstration — against the shipped gate over the 1,800 synthetic queries and the 50 stored ARC tasks with the shipped fitted set and with each local-rule candidate added, counts accidental invariants and records the block ``invariant_refute``; measured and not shipped).*

*Last altered 23 December 2026 (Phase 499: ``frame_ask`` measures the declared continuation on the 7 still-refused candidate-unread synthetic queries of ``COLOUR_INDUCTION_STUDY.md`` §20 — local probes up to 12 asks, the shipped ``ask_loop`` if unread, then the new readable frame probe if ambiguous — and the stored report is retaken with the ``frame_ask`` block; the candidate is not in the shipped ``FITTED``).*

*Last altered 23 December 2026 (Phase 498: ``local_rule_small`` measures the structured local-rule class ``CANDIDATE_SMALL`` of ``COLOUR_INDUCTION_STUDY.md`` §21 on the seen 50 stored ARC tasks and the 1,800 synthetic queries — its own fits and grades, and the synthetic reading with it added to the fitted list — and the stored report is retaken with the ``local_rule_small`` block; the candidate is not in the shipped ``FITTED``).*

*Last altered 23 December 2026 (Phase 497: ``local_rule_ask_needs`` works out what the 7 still-refused candidate-unread synthetic queries of ``COLOUR_INDUCTION_STUDY.md`` §19 need — more local probes, the shipped ask after a refuted candidate, or separating asks from the declared pools with the combined survivors — by measurement only; no solver, pool or family changes and the stored report is retaken with the ``local_rule_ask_needs`` block).*

*Last altered 23 December 2026 (Phase 496: ``local_rule_ask`` measures the local-neighbourhood ask of ``COLOUR_INDUCTION_STUDY.md`` §19 on the 1,800 synthetic queries with the task's own true rule as oracle at 3 asks and records the declared probe pool on the stored task ``396d80d7``; the candidate stays not shipped, the sets stay 15 families (1,350 queries) inside and 5 families (450 queries) outside and the stored report is retaken with the ask block).*

*Last altered 23 December 2026 (Phase 495: ``synthetic`` accepts an optional ``fitted`` list and ``local_rule_candidate`` measures the candidate family ``local_rule_3x3`` of ``COLOUR_INDUCTION_STUDY.md`` §18 on the seen 50 stored ARC tasks and the 1,800 synthetic queries; the candidate is not in the shipped ``FITTED``; the sets stay 15 families (1,350 queries) inside and 5 families (450 queries) outside and the stored report is retaken with the candidate block).*

*Last altered 23 December 2026 (Phase 494: no family and no set count changes; the line-drawing operator ``lines_to_hub`` joins ``COLOUR_INDUCTION_STUDY.md`` §17 and the stored report is retaken; the in-vocabulary set stays 15 families (1,350 queries) and the out-of-vocabulary set stays 5 families (450 queries)).*

*Last altered 23 December 2026 (Phase 493: no family and no set count changes; the per-object operator ``lift_objects`` joins ``COLOUR_INDUCTION_STUDY.md`` §16 and the stored report is retaken; the in-vocabulary set stays 15 families (1,350 queries) and the out-of-vocabulary set stays 5 families (450 queries)).*

*Last altered 23 December 2026 (Phase 492: the fresh in-vocabulary families
``chain3`` and ``chain4`` join ``IN_VOCAB``, following
``COLOUR_INDUCTION_STUDY.md`` §15; the in-vocabulary set is 15 families
(1,350 queries) and the out-of-vocabulary set stays 5 families (450
queries); the stored report records the chain ladder's cost).*

*Last altered 23 December 2026 (Phase 491: the fresh out-of-vocabulary
family ``recolour_by_exact_size`` joins ``OUT_VOCAB``, following
``COLOUR_INDUCTION_STUDY.md`` §14; the in-vocabulary set is 13 families
(1,170 queries) and the out-of-vocabulary set is 5 families (450 queries)).*

*Last altered 23 December 2026 (Phase 490: ``count_bar`` moves from
``OUT_VOCAB`` to ``IN_VOCAB`` and the fresh out-of-vocabulary family
``diagonal_line`` replaces it, following ``COLOUR_INDUCTION_STUDY.md`` §13;
the in-vocabulary set is 13 families (1,170 queries) and the out-of-vocabulary
set is 4 families (360 queries)).*

*Last altered 23 December 2026 (Phase 482: ``task_with_rule`` returns a
task's true rule beside its demonstrations and truth, for the ask loop of
``COLOUR_ASK_STUDY.md``).*

*Reconstructed 31 October 2026 (repository check): the original was lost in
the October 2026 reorganisation; rebuilt from ``MASTER_PLAN.md`` (Phase 178:
marks C1-C6, R1-R3, B, L, T; 1,080 in-vocabulary queries; 360 at three
demonstrations; the declared 90 %; ARC 2 of 50 right, 0 wrong; binary tasks
unchanged, 200 of 200), ``studies/GLM_ACADEMIC_PAPER.md`` §20.52 and
``STATUS.md`` §2.1 item 9, which record the marks' outcomes but not their
wording.  The wording below, the task families and their generator are this
reconstruction's, written into this module before its first run; they are
not the lost originals, and the figures they give are this generator's, not
the original's.*

What is measured
----------------
Fifteen in-vocabulary task families on colour grids, thirty queries each at
two, three and four demonstrations (1,350 queries), and five families
outside the vocabulary (450 queries), drawn by a fixed integer recurrence
(:class:`pipeline_kit.Stream`): ``flip_h``, ``gravity_down``, ``crop``,
``scale2``, ``tile2x2``, ``mirror_h``, ``complete_h`` (symmetry
completion), ``flip_v_then_scale2`` (two steps), ``colour_map``,
``recolour_by_size``, ``enclosed_fill``, ``half_logic``, ``count_bar``,
``chain3`` (three cell-permutation steps), ``chain4`` (four cell-permutation
steps); outside: ``translate_right``, ``extend_right``, ``hollow``,
``diagonal_line``, ``recolour_by_exact_size``.  (Phase 490 moved ``count_bar``
in and added ``diagonal_line`` outside; Phase 491 added
``recolour_by_exact_size`` outside; Phase 492 added ``chain3`` and
``chain4`` inside; the reconstruction had twelve inside and ``count_bar``
outside.)  Solvers:
**shipped** (the gate with the invariant reading, the span rule and the
unread rule); **no span rule** (a fitted family counts as tested by its fit);
**first take** (a survivor with an unread parameter is set aside, not a
refusal); **eager** (the first survivor with an output answers).  The
invariant reading is checked by reading every query again without it.  The
fifty stored ARC tasks are solved by ``tool arc``'s solver and every test
answer graded.

The marks (this reconstruction's wording, fixed before its first run)
---------------------------------------------------------------------
* **C1** shipped: 0 wrong on the twelve in-vocabulary families, every
  demonstration count;
* **C2** at three demonstrations at least 90 % of the in-vocabulary queries
  answered right;
* **C3** outside the vocabulary: 0 wrong, every demonstration count;
* **C4** the span rule earns its keep: without it at least one wrong answer
  (in or outside the vocabulary) that the shipped solver does not give;
* **C5** the invariant reading is lossless and does work: it skips at least
  one hypothesis, and reading every query without it changes no verdict and
  no answer;
* **C6** the gate earns its keep: the eager control gives at least one wrong
  in-vocabulary answer;
* **R1** ARC: 0 wrong of the stored tasks;
* **R2** ARC: more tasks right than the vision stack solves
  (:mod:`vision_stack`);
* **R3** ARC: at least 5 of the 50 right;
* **B** binary tasks unchanged: on 200 binary queries of the pipeline kit's
  families, the colour module's router and ``tool induce`` give exactly
  ``pipeline_kit.induce_text``'s verdict and answer;
* **L** ``ColourInduction.lean`` states its recorded theorems with no
  ``sorry`` (read through :func:`glm_universal.constants.lean_file`; not met
  when the file is missing);
* **T** ``tool induce`` answers a fixed colour task through the colour solver
  and ``tool arc 1e0a9b12`` is graded right.

Exactness
---------
Integers, tuples and strings only.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from .. import integrity
from . import colour_induction as ci
from . import pipeline_kit as pk

__all__ = ["DATA_PATH", "QUERIES", "DEMOS", "IN_VOCAB", "OUT_VOCAB",
           "task", "task_with_rule", "synthetic", "arc",
           "local_rule_candidate", "local_rule_ask", "local_rule_ask_needs",
           "local_rule_small", "frame_ask", "invariant_refute",
           "ask_coverage", "count_bar_ask", "shipping_decision",
           "governed_refusals", "governed_shipping", "outside_candidates",
           "binary",
           "compute", "measure",
           "write_measurements", "measurements", "state", "current",
           "colour_induction_report"]

_HERE = Path(__file__).resolve().parent
DATA_PATH: Path = _HERE / "_data" / "colour_induction_study.json"

QUERIES = 30
DEMOS: Tuple[int, ...] = (2, 3, 4)
BINARY_QUERIES = 200

_SOURCES: Tuple[str, ...] = (
    "reasoning/colour_induction_study.py",
    "reasoning/colour_induction.py",
    "reasoning/pipeline_kit.py",
    "reasoning/vision_stack.py",
    "runtime/toolbox.py",
)

Grid = ci.Grid

IN_VOCAB: Tuple[str, ...] = (
    "flip_h", "gravity_down", "crop", "scale2", "tile2x2", "mirror_h",
    "complete_h", "flip_v_then_scale2", "colour_map", "recolour_by_size",
    "enclosed_fill", "half_logic", "count_bar", "chain3", "chain4")
OUT_VOCAB: Tuple[str, ...] = ("translate_right", "extend_right", "hollow",
                              "diagonal_line", "recolour_by_exact_size")

TOOL_COLOUR = ("tool induce 120/300 -> 340/500 ; 210/003 -> 430/005 ? "
               "210/030")
TOOL_COLOUR_TRUE = "430/050"
TOOL_ARC = "tool arc 1e0a9b12"


# ── the generator ──────────────────────────────────────────────────────────

def _blank(h: int, w: int) -> List[List[int]]:
    return [[0] * w for _ in range(h)]


def _freeze(g: List[List[int]]) -> Grid:
    return tuple(tuple(r) for r in g)


def _colour(s: pk.Stream) -> int:
    return 1 + s.below(9)


def _sparse(s: pk.Stream, h: int, w: int, k_lo: int = 2, k_hi: int = 5
            ) -> Grid:
    """A background-0 grid with a few coloured cells (at most a third of
    the grid, so 0 stays the background)."""
    g = _blank(h, w)
    k = min(s.between(k_lo, k_hi), (h * w) // 3)
    placed = 0
    while placed < k:
        r, c = s.below(h), s.below(w)
        if g[r][c] == 0:
            g[r][c] = _colour(s)
            placed += 1
    return _freeze(g)


def _small(s: pk.Stream) -> Grid:
    """A small grid, about half coloured, for scaling, tiling, mirrors."""
    h, w = s.between(2, 3), s.between(2, 3)
    return _freeze([[(_colour(s) if s.below(2) else 0) for _ in range(w)]
                    for _ in range(h)])


def _object_on_field(s: pk.Stream) -> Grid:
    h, w = s.between(5, 7), s.between(5, 7)
    oh, ow = s.between(2, 3), s.between(2, 3)
    top, left = s.below(h - oh + 1), s.below(w - ow + 1)
    g = _blank(h, w)
    for r in range(oh):
        for c in range(ow):
            g[top + r][left + c] = _colour(s)
    return _freeze(g)


def _symmetric_with_holes(s: pk.Stream) -> Grid:
    """A left-right symmetric sparse pattern with some coloured cells of one
    side removed (each removed cell's mirror image kept)."""
    h, w = s.between(3, 5), s.between(4, 6)
    g = _blank(h, w)
    for r in range(h):
        for c in range((w + 1) // 2):
            if s.below(3) == 0:
                g[r][c] = g[r][w - 1 - c] = _colour(s)
    cells = [(r, c) for r in range(h) for c in range(w // 2)
             if g[r][c] and c != w - 1 - c]
    for r, c in cells:
        if s.below(2):
            if s.below(2):
                g[r][c] = 0
            else:
                g[r][w - 1 - c] = 0
    return _freeze(g)


def _dense(s: pk.Stream, palette: List[int]) -> Grid:
    h, w = s.between(2, 4), s.between(2, 4)
    return _freeze([[palette[s.below(len(palette))] for _ in range(w)]
                    for _ in range(h)])


def _dense45(s: pk.Stream) -> Grid:
    """A 4x4 to 5x5 grid, about half the cells coloured 1-5 on background
    0 (the sampler of the chain families, Phase 492)."""
    h, w = s.between(4, 5), s.between(4, 5)
    g = _blank(h, w)
    for r in range(h):
        for c in range(w):
            if s.below(2):
                g[r][c] = 1 + s.below(5)
    return _freeze(g)


_SHAPES: Tuple[Tuple[Tuple[int, int], ...], ...] = (
    ((0, 0),), ((0, 0), (0, 1)), ((0, 0), (1, 0)),
    ((0, 0), (0, 1), (0, 2)), ((0, 0), (1, 0), (1, 1)),
    ((0, 0), (0, 1), (1, 0), (1, 1)), ((0, 0), (0, 1), (0, 2), (0, 3)),
    ((0, 0), (1, 0), (2, 0), (2, 1), (2, 2)),
)


def _objects(s: pk.Stream, colour: int) -> Grid:
    """Two to four objects of one colour, none touching another."""
    h, w = s.between(6, 7), s.between(6, 7)
    g = _blank(h, w)
    want, tries = s.between(2, 4), 0
    placed = 0
    while placed < want and tries < 60:
        tries += 1
        shape = _SHAPES[s.below(len(_SHAPES))]
        top, left = s.below(h), s.below(w)
        cells = [(top + a, left + b) for a, b in shape]
        if any(r >= h or c >= w for r, c in cells):
            continue
        near = {(r + dr, c + dc) for r, c in cells
                for dr, dc in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))}
        if any(0 <= r < h and 0 <= c < w and g[r][c] for r, c in near):
            continue
        for r, c in cells:
            g[r][c] = colour
        placed += 1
    return _freeze(g)


def _outlines(s: pk.Stream, colour: int) -> Grid:
    h, w = s.between(5, 7), s.between(5, 7)
    g = _blank(h, w)
    rh, rw = s.between(3, h), s.between(3, w)
    top, left = s.below(h - rh + 1), s.below(w - rw + 1)
    for c in range(left, left + rw):
        g[top][c] = g[top + rh - 1][c] = colour
    for r in range(top, top + rh):
        g[r][left] = g[r][left + rw - 1] = colour
    return _freeze(g)


def _halves_input(s: pk.Stream, a: int, b: int, divider: int) -> Grid:
    h, k = 3, 3
    rows = []
    for _ in range(h):
        left = [a if s.below(2) else 0 for _ in range(k)]
        right = [b if s.below(2) else 0 for _ in range(k)]
        rows.append(tuple(left + [divider] + right))
    return tuple(rows)


def _filled_rects(s: pk.Stream, colour: int) -> Grid:
    h, w = s.between(5, 7), s.between(5, 7)
    g = _blank(h, w)
    rh, rw = s.between(3, h), s.between(3, w)
    top, left = s.below(h - rh + 1), s.below(w - rw + 1)
    for r in range(top, top + rh):
        for c in range(left, left + rw):
            g[r][c] = colour
    return _freeze(g)


Rule = Callable[[Grid], Grid]


def _make(name: str, s: pk.Stream, demos: int = 2
          ) -> Tuple[Callable[[pk.Stream], Grid], Rule]:
    """The input sampler and the true rule of one task of a family (the rule's
    parameters drawn once per task)."""
    bg = 0
    if name == "flip_h":
        return (lambda t: _sparse(t, t.between(3, 5), t.between(3, 5)),
                lambda g: tuple(tuple(reversed(r)) for r in g))
    if name == "gravity_down":
        return (lambda t: _sparse(t, t.between(3, 5), t.between(3, 5)),
                lambda g: ci.gravity(g, bg, "down"))
    if name == "crop":
        return _object_on_field, lambda g: ci.crop(g, bg)
    if name == "scale2":
        return _small, lambda g: ci.scale(g, 2)
    if name == "tile2x2":
        return _small, lambda g: ci.tile(g, 2, 2)
    if name == "mirror_h":
        return _small, lambda g: tuple(tuple(r) + tuple(reversed(r)) for r in g)
    if name == "complete_h":
        return _symmetric_with_holes, lambda g: ci.complete(g, bg, "h")
    if name == "flip_v_then_scale2":
        return _small, lambda g: ci.scale(tuple(reversed(g)), 2)
    if name == "colour_map":
        palette = sorted({_colour(s) for _ in range(4)} | {0})
        image = {c: s.below(10) for c in palette}
        return (lambda t: _dense(t, palette),
                lambda g: tuple(tuple(image[v] for v in r) for r in g))
    if name == "recolour_by_size":
        colour = _colour(s)
        classes = ("1", "2-3", "4-7")
        image = {k: _colour(s) for k in classes}

        def recolour(g: Grid) -> Grid:
            out = [list(r) for r in g]
            for col, cells in ci.components(g, bg):
                k = ci.size_bucket(len(cells))
                for r, c in cells:
                    out[r][c] = image.get(k, col)
            return _freeze(out)
        return (lambda t: _objects(t, colour)), recolour
    if name == "enclosed_fill":
        colour, fill = _colour(s), _colour(s)

        def filled(g: Grid) -> Grid:
            out = [list(r) for r in g]
            for r, c in ci._enclosed(g, bg):
                out[r][c] = fill
            return _freeze(out)
        return (lambda t: _outlines(t, colour)), filled
    if name == "half_logic":
        a, b, divider, mark = _colour(s), _colour(s), 5, _colour(s)
        op = ("and", "or", "xor", "left_only")[s.below(4)]

        def logic(g: Grid) -> Grid:
            out = []
            for row in g:
                left, right = row[:3], row[4:]
                cells = []
                for u, v in zip(left, right):
                    p, q = u != 0, v != 0
                    on = {"and": p and q, "or": p or q, "xor": p != q,
                          "left_only": p and not q}[op]
                    cells.append(mark if on else 0)
                out.append(tuple(cells))
            return tuple(out)
        return (lambda t: _halves_input(t, a, b, divider)), logic
    if name == "translate_right":
        def shifted(g: Grid) -> Grid:
            return tuple((0,) + tuple(r[:-1]) for r in g)

        def sample(t: pk.Stream) -> Grid:
            g = _sparse(t, t.between(3, 5), t.between(4, 5))
            return tuple(tuple(r[:-1]) + (0,) for r in g)
        return sample, shifted
    if name == "extend_right":
        def extended(g: Grid) -> Grid:
            out = []
            for r in g:
                row, cur = [], 0
                for v in r:
                    cur = v if v else cur
                    row.append(cur)
                out.append(tuple(row))
            return tuple(out)

        def sample(t: pk.Stream) -> Grid:
            h, w = t.between(3, 5), t.between(4, 6)
            g = _blank(h, w)
            for r in range(h):
                if t.below(2):
                    g[r][t.below(w - 1)] = _colour(t)
            return _freeze(g)
        return sample, extended
    if name == "hollow":
        colour = _colour(s)

        def hollowed(g: Grid) -> Grid:
            h, w = len(g), len(g[0])
            out = [list(r) for r in g]
            for r in range(1, h - 1):
                for c in range(1, w - 1):
                    if all(g[rr][cc] for rr, cc in ((r + 1, c), (r - 1, c),
                                                    (r, c + 1), (r, c - 1))):
                        out[r][c] = 0
            return _freeze(out)
        return (lambda t: _filled_rects(t, colour)), hollowed
    if name in ("chain3", "chain4"):
        def chained(g: Grid) -> Grid:
            h = tuple(tuple(reversed(r))
                      for r in ci.gravity(ci.gravity(g, bg, "left"),
                                          bg, "down"))
            return ci._transpose(h) if name == "chain4" else h
        return _dense45, chained
    if name == "count_bar":
        colour = _colour(s)

        def bar(g: Grid) -> Grid:
            k = len(ci.components(g, bg))
            return ((colour,) * k,)

        def sample(t: pk.Stream) -> Grid:
            h, w = t.between(4, 6), t.between(4, 6)
            g = _blank(h, w)
            for _ in range(t.between(1, 4)):
                g[t.below(h)][t.below(w)] = colour
            return _freeze(g)
        return sample, bar
    if name == "diagonal_line":
        colour = _colour(s)

        def diagonal(g: Grid) -> Grid:
            h, w = len(g), len(g[0])
            out = _blank(h, w)
            for i in range(min(h, w)):
                out[i][i] = colour
            return _freeze(out)

        def sample(t: pk.Stream) -> Grid:
            h, w = t.between(3, 5), t.between(3, 5)
            g = _blank(h, w)
            g[t.below(h)][t.below(w)] = colour
            return _freeze(g)
        return sample, diagonal
    if name == "recolour_by_exact_size":
        sizes = {4: 1, 5: 2, 6: 3, 7: 4}
        state = {"grid": 0}

        def exact(g: Grid) -> Grid:
            h, w = len(g), len(g[0])
            out = _blank(h, w)
            for col, cells in ci.components(g, bg):
                value = sizes.get(len(cells), col)
                for r, c in cells:
                    out[r][c] = value
            return _freeze(out)

        def exact_sample(t: pk.Stream) -> Grid:
            k = state["grid"]
            state["grid"] = k + 1
            g = _blank(7, 7)
            if k < demos:
                a, b, na, nb = 2 * k + 1, 2 * k + 2, 4, 6
            else:
                a, b, na, nb = 1, 2, 5, 7
            for c in range(na):
                g[0][c] = a
            for c in range(nb):
                g[6][c] = b
            return _freeze(g)
        return exact_sample, exact
    raise KeyError(name)


def task_with_rule(name: str, seed: int, demos: int):
    """``(pairs, (query, truth), rule)`` for one task (Phase 482: the true
    rule is returned too, so an ask loop can use it as the oracle)."""
    s = pk.Stream(seed * 7919 + sum(ord(c) for c in name) + 178)
    sample, rule = _make(name, s, demos)
    xs: List[Grid] = []
    tries = 0
    while len(xs) < demos + 1 and tries < 200:
        tries += 1
        x = sample(s)
        if x not in xs and rule(x) is not None:
            xs.append(x)
    pairs = [(x, rule(x)) for x in xs[:demos]]
    q = xs[demos]
    return pairs, (q, rule(q)), rule


def task(name: str, seed: int, demos: int):
    """``(pairs, (query, truth))`` for one task: ``demos`` demonstrations
    with distinct inputs, and a query input distinct from them."""
    pairs, truth, _rule = task_with_rule(name, seed, demos)
    return pairs, truth


# ── the synthetic measurement ──────────────────────────────────────────────

def _blank_tally() -> Dict[str, int]:
    return {"queries": 0, "right": 0, "wrong": 0, "refused": 0}


def _grade(r: Dict[str, object], truth: Grid) -> str:
    if r["status"] != "answered":
        return "refused"
    return "right" if r["answer"] == truth else "wrong"


SOLVERS: Dict[str, Dict[str, bool]] = {
    "shipped": {},
    "no_span_rule": {"span_rule": False},
    "first_take": {"unread_rule": False},
    "eager": {"gate": False},
}


def synthetic(fitted=None) -> Dict[str, object]:
    """Run the 1,800 synthetic queries; ``fitted`` is an optional fitted
    family list for the reading, default the shipped ``FITTED`` (Phase 495)."""
    sides = ("in", "out")
    totals = {s: {side: _blank_tally() for side in sides} for s in SOLVERS}
    by_demos = {str(d): {side: _blank_tally() for side in sides}
                for d in DEMOS}
    families = {f: {s: _blank_tally() for s in SOLVERS}
                for f in IN_VOCAB + OUT_VOCAB}
    statuses: Dict[str, int] = {}
    invariant = {"skipped": 0, "changed": [], "queries": 0}
    span_prevented: List[str] = []
    span_cost = 0
    first_take_wrong: List[str] = []
    chain_stat = {"queries": 0, "tried": 0, "bounded": 0, "skipped": 0,
                  "max_states": 0, "survivors": 0}
    for fam in IN_VOCAB + OUT_VOCAB:
        side = "in" if fam in IN_VOCAB else "out"
        for d in DEMOS:
            for q in range(QUERIES):
                pairs, (qx, qy) = task(fam, q + 1000 * d, d)
                reading = ci.read_task(pairs, qx, fitted=fitted)
                res = {s: ci.verdict(reading, **kw)
                       for s, kw in SOLVERS.items()}
                plain = ci.verdict(ci.read_task(pairs, qx, invariant=False,
                                                fitted=fitted))
                invariant["queries"] += 1
                invariant["skipped"] += reading["skipped_by_invariant"]
                ch = reading.get("chain", {})
                if isinstance(ch, dict) and ch.get("ran"):
                    chain_stat["queries"] += 1
                    chain_stat["tried"] += ch["tried"]
                    chain_stat["bounded"] += 1 if ch["bounded"] else 0
                    chain_stat["skipped"] += ch["skipped"]
                    chain_stat["max_states"] = max(chain_stat["max_states"],
                                                   ch["max_states"])
                    chain_stat["survivors"] += len(ch["survivors"])
                sh = res["shipped"]
                if (plain["status"], plain.get("answer")) != \
                        (sh["status"], sh.get("answer")):
                    invariant["changed"].append(f"{fam}/{d}/{q}")
                for s, r in res.items():
                    g = _grade(r, qy)
                    totals[s][side]["queries"] += 1
                    totals[s][side][g] += 1
                    families[fam][s]["queries"] += 1
                    families[fam][s][g] += 1
                g = _grade(sh, qy)
                by_demos[str(d)][side]["queries"] += 1
                by_demos[str(d)][side][g] += 1
                statuses[sh["status"]] = statuses.get(sh["status"], 0) + 1
                gn = _grade(res["no_span_rule"], qy)
                if gn == "wrong" and g != "wrong":
                    span_prevented.append(f"{fam}/{d}/{q}")
                if gn == "right" and g == "refused":
                    span_cost += 1
                if _grade(res["first_take"], qy) == "wrong":
                    first_take_wrong.append(f"{fam}/{d}/{q}")
    return {"totals": totals, "by_demos": by_demos, "families": families,
            "statuses": statuses, "invariant": invariant,
            "span_rule": {"prevented": span_prevented, "cost": span_cost},
            "first_take_wrong": first_take_wrong, "chain": chain_stat}


# ── ARC ────────────────────────────────────────────────────────────────────

def _vision_solved(tasks: Dict[str, Dict[str, object]]) -> List[str]:
    """The stored tasks whose first test the vision stack solves, run on the
    same task files (its own data path is not consulted)."""
    from . import vision_stack as vs
    solved = []
    for name, t in sorted(tasks.items()):
        train = tuple((vs._grid(p["input"]), vs._grid(p["output"]))
                      for p in t["train"])
        first = t["test"][0]
        puzzle = vs.Puzzle(name=name, train=train,
                           test_input=vs._grid(first["input"]),
                           test_output=(vs._grid(first["output"])
                                        if "output" in first else None))
        if vs.attempt(puzzle).solved_test:
            solved.append(name)
    return solved


def arc() -> Dict[str, object]:
    names = ci.arc_names()
    tasks = {n: ci.arc_task(n) for n in names}
    rows = {n: ci.arc_solve(tasks[n])["status"] for n in names}
    right = sorted(n for n, s in rows.items() if s == "right")
    wrong = sorted(n for n, s in rows.items() if s == "wrong")
    return {"tasks": len(names), "right": right, "wrong": wrong,
            "refused": len(names) - len(right) - len(wrong),
            "vision_stack_solved": _vision_solved(tasks) if names else []}


def local_rule_candidate() -> Dict[str, object]:
    """Measure the candidate fitted 3x3 local background rule
    (``colour_induction.CANDIDATE_FITTED``) on the seen 50 stored ARC tasks
    and the 1,800 synthetic queries with it added to the fitted list
    (Phase 495, ``COLOUR_INDUCTION_STUDY.md`` §18).  The candidate is not in
    the shipped ``FITTED``."""
    fam = ci.CANDIDATE_FITTED
    fams = ci.FITTED_LEGACY + (fam,)
    names = ci.arc_names()
    fits: List[str] = []
    details: Dict[str, Dict[str, object]] = {}
    right: List[str] = []
    wrong: List[str] = []
    for name in names:
        task = ci.arc_task(name)
        if task is None:
            continue
        pairs = [(ci._g(p["input"]), ci._g(p["output"]))
                 for p in task["train"]]
        first = task["test"][0]
        q = ci._g(first["input"])
        want = ci._g(first["output"]) if "output" in first else None
        bg = ci.background(pairs, q)
        table = fam.fit(pairs, bg)
        if table is not None:
            fits.append(name)
            out, unread = fam.apply(table, q, bg)
            grade = ("refused" if unread else
                     "right" if out == want else "wrong")
            details[name] = {
                "keys": len(table), "unread": len(unread),
                "tested": ci._loo_tested(fam, pairs, bg),
                "test": grade}
        r = ci.verdict(ci.read_task(pairs, q, fitted=fams))
        if r["status"] == "answered":
            if r["answer"] == want:
                right.append(name)
            else:
                wrong.append(name)
    arc_block = {"tasks": len(names), "fits": sorted(fits),
                 "details": details, "right": sorted(right),
                 "wrong": sorted(wrong),
                 "refused": len(names) - len(right) - len(wrong)}
    syn = synthetic(fitted=fams)
    return {
        "family": fam.name, "shipped": False, "arc": arc_block,
        "synthetic": {
            "in": syn["totals"]["shipped"]["in"],
            "out": syn["totals"]["shipped"]["out"],
            "no_span_rule": syn["totals"]["no_span_rule"],
            "first_take": syn["totals"]["first_take"],
            "eager": syn["totals"]["eager"],
            "by_demos": {d: syn["by_demos"][d]["in"]
                         for d in sorted(syn["by_demos"])},
            "statuses": syn["statuses"],
            "invariant": {"skipped": syn["invariant"]["skipped"],
                          "changed": len(syn["invariant"]["changed"])},
            "span_rule": {"prevented": len(syn["span_rule"]["prevented"]),
                          "cost": syn["span_rule"]["cost"]},
            "first_take_wrong": len(syn["first_take_wrong"]),
            "chain": syn["chain"],
        },
    }


def local_rule_ask() -> Dict[str, object]:
    """Measure the local-neighbourhood ask of the candidate family
    (``colour_induction.CANDIDATE_FITTED``) on the 1,800 synthetic queries
    with the task's own true rule as oracle at ``max_asks=3``, and the
    declared probe pool on the stored task ``396d80d7`` (Phase 496,
    ``COLOUR_INDUCTION_STUDY.md`` §19).  The candidate is not in the
    shipped ``FITTED`` and the shipped ask loop is unchanged."""
    fam = ci.CANDIDATE_FITTED
    fams = ci.FITTED_LEGACY + (fam,)
    max_asks = 3
    queries = unread = right = wrong = refused = asks = no_input = 0
    by_demos: Dict[str, Dict[str, int]] = {
        str(d): {"unread": 0, "right": 0, "wrong": 0,
                 "refused": 0, "asks": 0}
        for d in sorted(DEMOS)}
    for fam_name in IN_VOCAB + OUT_VOCAB:
        for d in DEMOS:
            for qn in range(QUERIES):
                seed = qn + 1000 * d
                pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
                queries += 1
                reading = ci.read_task(pairs, qx, fitted=fams)
                if not any(s.name == fam.name and s.unread
                           for s in reading["survivors"]):
                    continue
                unread += 1
                row = by_demos[str(d)]
                row["unread"] += 1
                loop = ci.local_rule_ask_loop(pairs, qx, rule,
                                              max_asks=max_asks)
                row["asks"] += len(loop["asks"])
                asks += len(loop["asks"])
                if loop["no_input"]:
                    no_input += 1
                if loop["status"] == "answered":
                    key = "right" if loop["answer"] == qy else "wrong"
                else:
                    key = "refused"
                row[key] += 1
                if key == "right":
                    right += 1
                elif key == "wrong":
                    wrong += 1
                else:
                    refused += 1
    # the stored task the candidate fits: the probe pool only, since stored
    # tasks carry no true rule to answer a probe
    task = ci.arc_task("396d80d7")
    pairs = [(ci._g(p["input"]), ci._g(p["output"]))
             for p in task["train"]]
    query = ci._g(task["test"][0]["input"])
    bg = ci.background(pairs, query)
    table = fam.fit(pairs, bg)
    _out, unread_labels = fam.apply(table, query, bg)
    pool = ci.local_rule_pool(pairs, query, bg)
    first = pool[0] if pool else None
    keys = [k for k in sorted({ci._neighbourhood_3x3(query, r, c, bg)
                               for r in range(len(query))
                               for c in range(len(query[0]))
                               if query[r][c] == bg}) if k not in table]
    centre = (ci._neighbourhood_3x3(first, 1, 1, bg)
              if first is not None else None)
    stored = {
        "task": "396d80d7", "background": bg, "keys": len(table),
        "unread": len(unread_labels), "pool": len(pool),
        "first_probe": None if first is None else ci.grid_text(first),
        "first_key": None if not keys else "".join(str(v) for v in keys[0]),
        "centre_is_unread_key": bool(first is not None and keys
                                     and centre == keys[0]),
        "asked": False,
    }
    return {"family": fam.name, "shipped": False, "max_asks": max_asks,
            "queries": queries, "unread": unread, "right": right,
            "wrong": wrong, "refused": refused, "asks": asks,
            "no_input": no_input, "by_demos": by_demos,
            "stored": stored}


def _demos_after_asks(pairs, asks) -> list:
    """The demonstrations after the asks of a loop: each grid reply is added
    as a demonstration pair (Phase 497)."""
    demos = list(pairs)
    for a in asks:
        if a["reply"] is not None:
            demos.append((ci.parse_grid(a["input"]),
                          ci.parse_grid(a["reply"])))
    return demos


def _separating_asks(demos, query, rule, max_asks: int) -> Dict[str, object]:
    """Ask the oracle for the grid that the Phase 483 choice rule picks over
    the declared pools (``candidate_pool`` then ``fallback_pool``) for the
    combined survivors, up to ``max_asks`` times, and read afresh after each
    grid reply (Phase 497).  The outcome information uses the fitted list
    ``FITTED + (CANDIDATE_FITTED,)`` so the candidate is a survivor too."""
    fams = ci.FITTED_LEGACY + (ci.CANDIDATE_FITTED,)
    demos = list(demos)
    asks: List[Dict[str, object]] = []
    for _ in range(max_asks):
        reading = ci.read_task(demos, query, fitted=fams)
        v = ci.verdict(reading)
        if v["status"] != "ambiguous":
            break
        bg = int(reading["background"])
        surv = reading["survivors"]
        info = ci._outcome_info(reading, demos, bg, fitted=fams)
        on_query = [info(s, query)[0] for s in surv]
        cands = ci.candidate_pool(demos, query, bg) \
            + ci.fallback_pool(demos, query, bg)
        best = ci._pick_choice(surv, info, on_query, cands)
        if best is None:
            break
        _key, x, _chosen = best
        y = rule(x)
        asks.append({"input": ci.grid_text(x),
                     "reply": None if y is None else ci.grid_text(y)})
        if y is None:
            break
        demos = demos + [(x, y)]
    reading = ci.read_task(demos, query, fitted=fams)
    v = ci.verdict(reading)
    return {"asks": asks, "status": v["status"], "verdict": v,
            "demos": demos}


def local_rule_ask_needs() -> Dict[str, object]:
    """Work out what the 7 still-refused candidate-unread synthetic queries
    of :func:`local_rule_ask` need (Phase 497,
    ``COLOUR_INDUCTION_STUDY.md`` §20).

    Finds the refused set as :func:`local_rule_ask` does (a
    ``local_rule_3x3`` survivor with unread labels on the query, and the
    local-neighbourhood ask at 3 asks not answered), then continues each
    query in a fixed order: local probes up to ``max_asks=12`` (need
    ``more_local``); if ``unread``, the shipped ``ask_loop`` at 3 asks on the
    demonstrations so far (need ``shipped_after_local``); if ``ambiguous``,
    up to 8 separating asks from the declared pools with the combined
    survivors (need ``separating_after_local``).  No solver, pool or family
    changes; the candidate is not in the shipped ``FITTED``."""
    fam = ci.CANDIDATE_FITTED
    fams = ci.FITTED_LEGACY + (fam,)
    max_local, max_shipped, max_sep = 12, 3, 8
    records: List[Dict[str, object]] = []
    for fam_name in IN_VOCAB + OUT_VOCAB:
        for d in DEMOS:
            for qn in range(QUERIES):
                seed = qn + 1000 * d
                pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
                reading = ci.read_task(pairs, qx, fitted=fams)
                if not any(s.name == fam.name and s.unread
                           for s in reading["survivors"]):
                    continue
                first = ci.local_rule_ask_loop(pairs, qx, rule, max_asks=3)
                if first["status"] == "answered":
                    continue
                status_at_3 = first["status"]
                local = ci.local_rule_ask_loop(pairs, qx, rule,
                                               max_asks=max_local)
                local_asks = len(local["asks"])
                shipped_asks = sep_asks = 0
                if local["status"] == "answered":
                    need = "more_local"
                    final_status = local["status"]
                    final_answer = local.get("answer")
                    final_surv = list(local["survivors"])
                elif local["status"] == "ambiguous":
                    need = "separating_after_local"
                    demos = _demos_after_asks(pairs, local["asks"])
                    sep = _separating_asks(demos, qx, rule, max_sep)
                    sep_asks = len(sep["asks"])
                    final_status = sep["verdict"]["status"]
                    final_answer = sep["verdict"].get("answer")
                    final_surv = list(sep["verdict"]["survivors"])
                else:
                    need = "shipped_after_local"
                    demos = _demos_after_asks(pairs, local["asks"])
                    shipped = ci.ask_loop(demos, qx, rule,
                                          max_asks=max_shipped,
                                          count_probes=False,
                                          governed_probes=False,
                                          fitted=ci.FITTED_LEGACY)
                    shipped_asks = len(shipped["asks"])
                    final_status = shipped["status"]
                    final_answer = shipped.get("answer")
                    final_surv = list(shipped["survivors"])
                grade = ("refused" if final_status != "answered"
                         else "right" if final_answer == qy else "wrong")
                records.append({
                    "family": fam_name, "demos": d, "query": qn,
                    "seed": seed, "status_at_3": status_at_3,
                    "need": need, "local_asks": local_asks,
                    "shipped_asks": shipped_asks,
                    "separating_asks": sep_asks, "status": final_status,
                    "grade": grade, "survivors": final_surv})

    def _sum(key: str) -> int:
        return sum(int(r[key]) for r in records)    # type: ignore[arg-type]

    return {
        "family": fam.name, "shipped": False,
        "max_local_asks": max_local, "max_shipped_asks": max_shipped,
        "max_separating_asks": max_sep,
        "queries": len(records),
        "right": sum(1 for r in records if r["grade"] == "right"),
        "wrong": sum(1 for r in records if r["grade"] == "wrong"),
        "refused": sum(1 for r in records if r["grade"] == "refused"),
        "asks": _sum("local_asks") + _sum("shipped_asks")
        + _sum("separating_asks"),
        "local_asks": _sum("local_asks"),
        "shipped_asks": _sum("shipped_asks"),
        "separating_asks": _sum("separating_asks"),
        "more_local": sum(1 for r in records
                          if r["need"] == "more_local"),
        "shipped_after_local": sum(
            1 for r in records if r["need"] == "shipped_after_local"),
        "separating_after_local": sum(
            1 for r in records if r["need"] == "separating_after_local"),
        "list": records,
    }


def local_rule_small() -> Dict[str, object]:
    """Measure the candidate structured local-rule class with few parameters
    (``colour_induction.CANDIDATE_SMALL``) on the seen 50 stored ARC tasks
    and the 1,800 synthetic queries (Phase 498,
    ``COLOUR_INDUCTION_STUDY.md`` §21).  The candidate is not in the shipped
    ``FITTED``.  Records the stored tasks it fits and the tally with it added,
    its own fits and grades on the synthetic queries, and the synthetic
    reading with it added to the fitted list."""
    fam = ci.CANDIDATE_SMALL
    fams = ci.FITTED_LEGACY + (fam,)
    names = ci.arc_names()
    fits: List[str] = []
    right: List[str] = []
    wrong: List[str] = []
    for name in names:
        item = ci.arc_task(name)
        if item is None:
            continue
        pairs = [(ci._g(p["input"]), ci._g(p["output"]))
                 for p in item["train"]]
        first = item["test"][0]
        q = ci._g(first["input"])
        want = ci._g(first["output"]) if "output" in first else None
        bg = ci.background(pairs, q)
        rules = fam.fit(pairs, bg)
        if rules is not None:
            fits.append(name)
        r = ci.verdict(ci.read_task(pairs, q, fitted=fams))
        if r["status"] == "answered":
            if r["answer"] == want:
                right.append(name)
            else:
                wrong.append(name)
    arc_block = {"tasks": len(names), "fits": sorted(fits),
                 "right": sorted(right), "wrong": sorted(wrong),
                 "refused": len(names) - len(right) - len(wrong)}
    own: Dict[str, object] = {"fits": 0, "right": 0, "wrong": 0,
                              "unread": 0, "list": []}
    own_list: List[Dict[str, object]] = []
    for fam_name in IN_VOCAB + OUT_VOCAB:
        for d in DEMOS:
            for qn in range(QUERIES):
                seed = qn + 1000 * d
                pairs, (qx, qy) = task(fam_name, seed, d)
                bg = ci.background(pairs, qx)
                rules = fam.fit(pairs, bg)
                if rules is None:
                    continue
                out, unread = fam.apply(rules, qx, bg)
                if unread:
                    grade = "unread"
                elif out == qy:
                    grade = "right"
                else:
                    grade = "wrong"
                own[grade] = int(own[grade]) + 1    # type: ignore[arg-type]
                own["fits"] = int(own["fits"]) + 1  # type: ignore[arg-type]
                own_list.append({"family": fam_name, "demos": d, "query": qn,
                                 "seed": seed, "rules": len(rules),
                                 "grade": grade})
    own["list"] = own_list
    syn = synthetic(fitted=fams)
    return {
        "family": fam.name, "shipped": False,
        "rule_shapes": ["copy", "shadow", "trigger", "count"],
        "rules": {"copy": 8, "shadow": 72, "trigger": 576, "count": 72,
                  "total": 728},
        "arc": arc_block, "own": own,
        "synthetic": {
            "in": syn["totals"]["shipped"]["in"],
            "out": syn["totals"]["shipped"]["out"],
            "no_span_rule": syn["totals"]["no_span_rule"],
            "first_take": syn["totals"]["first_take"],
            "eager": syn["totals"]["eager"],
            "by_demos": {d: syn["by_demos"][d]["in"]
                         for d in sorted(syn["by_demos"])},
            "statuses": syn["statuses"],
            "invariant": {"skipped": syn["invariant"]["skipped"],
                          "changed": len(syn["invariant"]["changed"])},
            "span_rule": {"prevented": len(syn["span_rule"]["prevented"]),
                          "cost": syn["span_rule"]["cost"]},
            "first_take_wrong": len(syn["first_take_wrong"]),
            "chain": syn["chain"],
        },
    }


def frame_ask() -> Dict[str, object]:
    """Measure the declared continuation of Phase 499 on the 7 still-refused
    candidate-unread synthetic queries of §20 (``COLOUR_INDUCTION_STUDY.md``
    §22): local probes up to ``max_asks=12`` (``more_local``); if ``unread``,
    the shipped ``ask_loop`` at 3 asks (``shipped_after_local``); if
    ``ambiguous``, the new readable frame probe ``ci.frame_ask_loop`` at 3
    asks (``frame_after_local``).  No solver, pool or family changes; the
    candidate is not in the shipped ``FITTED``."""
    fam = ci.CANDIDATE_FITTED
    fams = ci.FITTED_LEGACY + (fam,)
    max_local, max_shipped, max_frame = 12, 3, 3
    records: List[Dict[str, object]] = []
    for fam_name in IN_VOCAB + OUT_VOCAB:
        for d in DEMOS:
            for qn in range(QUERIES):
                seed = qn + 1000 * d
                pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
                reading = ci.read_task(pairs, qx, fitted=fams)
                if not any(s.name == fam.name and s.unread
                           for s in reading["survivors"]):
                    continue
                first = ci.local_rule_ask_loop(pairs, qx, rule, max_asks=3)
                if first["status"] == "answered":
                    continue
                local = ci.local_rule_ask_loop(pairs, qx, rule,
                                               max_asks=max_local)
                local_asks = len(local["asks"])
                shipped_asks = frame_asks = 0
                frame_pool = 0
                frames: List[Dict[str, object]] = []
                if local["status"] == "answered":
                    need = "more_local"
                    final_status = local["status"]
                    final_answer = local.get("answer")
                    final_surv = list(local["survivors"])
                elif local["status"] == "ambiguous":
                    need = "frame_after_local"
                    demos = _demos_after_asks(pairs, local["asks"])
                    bg = ci.background(demos, qx)
                    frame_pool = len(ci.frame_probe_pool(demos, qx, bg))
                    loop = ci.frame_ask_loop(demos, qx, rule,
                                             max_asks=max_frame)
                    frames = [{k: a[k] for k in ("input", "candidate",
                                                  "reply", "refutes",
                                                  "status")}
                              for a in loop["asks"]]
                    frame_asks = len(frames)
                    final_status = loop["status"]
                    final_answer = loop.get("answer")
                    final_surv = list(loop["survivors"])
                else:
                    need = "shipped_after_local"
                    demos = _demos_after_asks(pairs, local["asks"])
                    shipped = ci.ask_loop(demos, qx, rule,
                                          max_asks=max_shipped,
                                          count_probes=False,
                                          governed_probes=False,
                                          fitted=ci.FITTED_LEGACY)
                    shipped_asks = len(shipped["asks"])
                    final_status = shipped["status"]
                    final_answer = shipped.get("answer")
                    final_surv = list(shipped["survivors"])
                grade = ("refused" if final_status != "answered"
                         else "right" if final_answer == qy else "wrong")
                records.append({
                    "family": fam_name, "demos": d, "query": qn,
                    "seed": seed, "need": need, "local_asks": local_asks,
                    "shipped_asks": shipped_asks,
                    "frame_asks": frame_asks, "frame_pool": frame_pool,
                    "status": final_status, "grade": grade,
                    "survivors": final_surv, "frames": frames})

    def _sum(key: str) -> int:
        return sum(int(r[key]) for r in records)    # type: ignore[arg-type]

    return {
        "family": fam.name, "shipped": False,
        "max_local_asks": max_local, "max_shipped_asks": max_shipped,
        "max_frame_asks": max_frame,
        "queries": len(records),
        "right": sum(1 for r in records if r["grade"] == "right"),
        "wrong": sum(1 for r in records if r["grade"] == "wrong"),
        "refused": sum(1 for r in records if r["grade"] == "refused"),
        "asks": _sum("local_asks") + _sum("shipped_asks")
        + _sum("frame_asks"),
        "local_asks": _sum("local_asks"),
        "shipped_asks": _sum("shipped_asks"),
        "frame_asks": _sum("frame_asks"),
        "more_local": sum(1 for r in records
                          if r["need"] == "more_local"),
        "shipped_after_local": sum(
            1 for r in records if r["need"] == "shipped_after_local"),
        "frame_after_local": sum(
            1 for r in records if r["need"] == "frame_after_local"),
        "list": records,
    }


def _vgrade(v: Dict[str, object], truth: Optional[Grid]) -> str:
    if v["status"] != "answered":
        return "refused"
    return "right" if v.get("answer") == truth else "wrong"


def invariant_refute() -> Dict[str, object]:
    """Measure Phase 500 (``COLOUR_INDUCTION_STUDY.md`` §23): compare the
    shipped gate with the gate refined by ``ci.refute_by_invariant`` on the
    1,800 synthetic queries and the 50 stored ARC tasks, with the shipped
    ``FITTED``, with ``CANDIDATE_FITTED`` added and with ``CANDIDATE_SMALL``
    added; count accidental invariants; measure the candidates' own wrong
    fits and the 7 still-refused queries of §20; and apply the declared
    decision rule.  No solver, family or operator changes."""
    def _gshape(g: Grid) -> Tuple[int, int]:
        return (len(g), len(g[0]))

    def _gcounts(g: Grid) -> Dict[int, int]:
        counts: Dict[int, int] = {}
        for row in g:
            for colour in row:
                counts[colour] = counts.get(colour, 0) + 1
        return counts

    sets = (
        ("shipped", ci.FITTED_LEGACY),
        ("local_rule_3x3", ci.FITTED_LEGACY + (ci.CANDIDATE_FITTED,)),
        ("local_rule_small", ci.FITTED_LEGACY + (ci.CANDIDATE_SMALL,)),
    )
    accidental: Dict[str, int] = {"shape": 0, "counts": 0,
                                   "new_colour": 0}
    accidental_list: List[Dict[str, object]] = []
    for fam_name in IN_VOCAB + OUT_VOCAB:
        for d in DEMOS:
            for qn in range(QUERIES):
                seed = qn + 1000 * d
                pairs, (qx, qy) = task(fam_name, seed, d)
                inv = ci.read_invariants(pairs)
                if inv["shape_kept"] and _gshape(qy) != _gshape(qx):
                    accidental["shape"] += 1
                    accidental_list.append({
                        "family": fam_name, "demos": d, "query": qn,
                        "invariant": "shape"})
                if inv["counts_kept"] and _gcounts(qy) != _gcounts(qx):
                    accidental["counts"] += 1
                    accidental_list.append({
                        "family": fam_name, "demos": d, "query": qn,
                        "invariant": "counts"})
                if inv["no_new_colour"] and not (
                        set(_gcounts(qy)) <= set(_gcounts(qx))):
                    accidental["new_colour"] += 1
                    accidental_list.append({
                        "family": fam_name, "demos": d, "query": qn,
                        "invariant": "new_colour"})

    synthetic: Dict[str, object] = {}
    candidate_fits: Dict[str, object] = {}
    refused_seven: Dict[str, object] = {"queries": 0, "refuted": 0,
                                        "list": []}
    arc: Dict[str, object] = {}
    names = ci.arc_names()
    for label, fitted in sets:
        base = {"in": {"right": 0, "wrong": 0, "refused": 0},
                "out": {"right": 0, "wrong": 0, "refused": 0}}
        refined = {"in": {"right": 0, "wrong": 0, "refused": 0},
                   "out": {"right": 0, "wrong": 0, "refused": 0}}
        statuses: Dict[str, int] = {}
        ref_q = ref_s = ref_wrong = ref_right = 0
        changed: List[Dict[str, object]] = []
        cand = {ci.CANDIDATE_FITTED.name: ci.CANDIDATE_FITTED,
                ci.CANDIDATE_SMALL.name: ci.CANDIDATE_SMALL}.get(label)
        cf: Dict[str, object] = {"fits": 0, "right": 0, "wrong": 0,
                                 "unread": 0, "wrong_refuted": 0,
                                 "list": []}
        for fam_name in IN_VOCAB + OUT_VOCAB:
            side = "in" if fam_name in IN_VOCAB else "out"
            for d in DEMOS:
                for qn in range(QUERIES):
                    seed = qn + 1000 * d
                    pairs, (qx, qy), rule = task_with_rule(fam_name, seed,
                                                           d)
                    reading = ci.read_task(pairs, qx, fitted=fitted)
                    vb = ci.verdict(reading)
                    r2 = ci.refute_by_invariant(pairs, qx, reading)
                    vn = ci.verdict(r2)
                    ref = r2["refuted"]
                    if ref:
                        ref_q += 1
                        ref_s += len(ref)
                        wrong_names = {s.name
                                       for s in reading["survivors"]
                                       if not s.unread
                                       and s.output is not None
                                       and s.output != qy}
                        for item in ref:
                            if item["name"] in wrong_names:
                                ref_wrong += 1
                            else:
                                ref_right += 1
                    gb = _vgrade(vb, qy)
                    gn = _vgrade(vn, qy)
                    base[side][gb] += 1
                    refined[side][gn] += 1
                    st = str(vn["status"])
                    statuses[st] = statuses.get(st, 0) + 1
                    if (vb["status"], vb.get("answer")) != (
                            vn["status"], vn.get("answer")):
                        changed.append({
                            "family": fam_name, "demos": d, "query": qn,
                            "seed": seed, "from_status": vb["status"],
                            "to_status": vn["status"], "from_grade": gb,
                            "to_grade": gn,
                            "refuted": [{"name": it["name"],
                                         "kind": it["kind"],
                                         "breaks": list(it["breaks"])}
                                        for it in ref]})
                    if cand is not None:
                        bg = ci.background(pairs, qx)
                        p = cand.fit(pairs, bg)
                        if p is not None:
                            cf["fits"] += 1
                            out, un = cand.apply(p, qx, bg)
                            if un:
                                cf["unread"] += 1
                            elif out == qy:
                                cf["right"] += 1
                            else:
                                cf["wrong"] += 1
                                b = ci.invariant_breaks(pairs, qx, out)
                                if b:
                                    cf["wrong_refuted"] += 1
                                    cf["list"].append({
                                        "family": fam_name, "demos": d,
                                        "query": qn, "seed": seed,
                                        "breaks": list(b)})
                    if label == "local_rule_3x3":
                        loc = [s for s in reading["survivors"]
                               if s.name == ci.CANDIDATE_FITTED.name
                               and s.unread]
                        if loc:
                            loop = ci.local_rule_ask_loop(
                                pairs, qx, rule, max_asks=3)
                            if loop["status"] != "answered":
                                s = [x for x in reading["survivors"]
                                     if x.name == ci.CANDIDATE_FITTED.name][0]
                                b = ci.invariant_breaks(pairs, qx, s.output)
                                refused_seven["list"].append({
                                    "family": fam_name, "demos": d,
                                    "query": qn, "seed": seed,
                                    "breaks": list(b)})
                                if b:
                                    refused_seven["refuted"] += 1
        refused_seven["queries"] = len(refused_seven["list"])
        synthetic[label] = {
            "base": base, "refined": refined,
            "statuses_refined": statuses,
            "refuted_queries": ref_q, "refuted_survivors": ref_s,
            "refuted_wrong": ref_wrong, "refuted_right": ref_right,
            "changed": len(changed), "list": changed}
        if cand is not None:
            candidate_fits[label] = cf

        arc_base = {"right": 0, "wrong": 0, "refused": 0}
        arc_refined = {"right": 0, "wrong": 0, "refused": 0}
        arc_rows: List[Dict[str, object]] = []
        arc_ref_q = arc_ref_s = 0
        for name in names:
            t = ci.arc_task(name)
            pairs = [(ci._g(p["input"]), ci._g(p["output"]))
                     for p in t["train"]]
            first = t["test"][0]
            q = ci._g(first["input"])
            want = (ci._g(first["output"]) if "output" in first
                    else None)
            reading = ci.read_task(pairs, q, fitted=fitted)
            vb = ci.verdict(reading)
            r2 = ci.refute_by_invariant(pairs, q, reading)
            vn = ci.verdict(r2)
            ref = r2["refuted"]
            if ref:
                arc_ref_q += 1
                arc_ref_s += len(ref)
            gb = _vgrade(vb, want)
            gn = _vgrade(vn, want)
            arc_base[gb] += 1
            arc_refined[gn] += 1
            if (vb["status"], vb.get("answer")) != (
                    vn["status"], vn.get("answer")):
                arc_rows.append({
                    "task": name, "from_status": vb["status"],
                    "to_status": vn["status"], "from_grade": gb,
                    "to_grade": gn,
                    "refuted": [{"name": it["name"], "kind": it["kind"],
                                 "breaks": list(it["breaks"])}
                                for it in ref]})
        arc[label] = {
            "tasks": len(names), "base": arc_base, "refined": arc_refined,
            "refuted_queries": arc_ref_q,
            "refuted_survivors": arc_ref_s,
            "changed": len(arc_rows), "list": arc_rows}

    def _tot(block: Dict[str, object]) -> Tuple[int, int]:
        return (int(block["in"]["right"]) + int(block["out"]["right"]),
                int(block["in"]["wrong"]) + int(block["out"]["wrong"]))

    ok = True
    br, _bw = _tot(synthetic["shipped"]["base"])
    rr, rw = _tot(synthetic["shipped"]["refined"])
    if not (rr >= br and rw == 0):
        ok = False
    for label in ("local_rule_3x3", "local_rule_small"):
        br, _bw = _tot(synthetic[label]["base"])
        rr, rw = _tot(synthetic[label]["refined"])
        if not (rr > br and rw == 0):
            ok = False
    for label in ("shipped", "local_rule_3x3", "local_rule_small"):
        ab = arc[label]["base"]
        ar = arc[label]["refined"]
        if not (ar["right"] >= ab["right"] + 1 and ar["wrong"] == 0):
            ok = False
    return {
        "shipped": ok,
        "decision": "shipped" if ok else "not_shipped",
        "labels": [label for label, _ in sets],
        "synthetic": synthetic,
        "accidental": accidental,
        "accidental_list": accidental_list,
        "candidate_fits": candidate_fits,
        "refused_seven": refused_seven,
        "arc": arc,
    }


def ask_coverage() -> Dict[str, object]:
    """Measure Phase 501 (``COLOUR_INDUCTION_STUDY.md`` §24): run the
    declared asking continuation on every in-vocabulary synthetic query that
    the shipped gate refuses as ``ambiguous`` or ``unread`` (the askable
    refusals), in the fixed order local probes (``local_rule_ask_loop``,
    ``max_asks=12``), then the shipped ask (``ask_loop``, ``max_asks=3``),
    then the readable frame probe (``frame_ask_loop``, ``max_asks=3``), each
    on the demonstrations so far; and measure each stage alone on the same
    set from the original demonstrations.  No solver, family, pool or ask
    code changes; nothing is shipped."""
    fam = ci.CANDIDATE_FITTED
    max_local, max_shipped, max_frame = 12, 3, 3
    baseline: Dict[str, int] = {}
    base_right = base_wrong = 0
    askable: List[Tuple] = []
    for fam_name in IN_VOCAB:
        for d in DEMOS:
            for qn in range(QUERIES):
                seed = qn + 1000 * d
                pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
                vb = ci.verdict(ci.read_task(pairs, qx,
                                             fitted=ci.FITTED_LEGACY))
                st_name = str(vb["status"])
                baseline[st_name] = baseline.get(st_name, 0) + 1
                if st_name == "answered":
                    if vb.get("answer") == qy:
                        base_right += 1
                    else:
                        base_wrong += 1
                    continue
                if st_name not in ("ambiguous", "unread"):
                    continue
                askable.append((fam_name, d, qn, seed, pairs, qx, qy, rule,
                                st_name))
    records: List[Dict[str, object]] = []
    for (fam_name, d, qn, seed, pairs, qx, qy, rule,
         start_status) in askable:
        demos = list(pairs)
        local = ci.local_rule_ask_loop(demos, qx, rule,
                                       max_asks=max_local)
        local_asks = len(local["asks"])
        demos = _demos_after_asks(demos, local["asks"])
        final = local
        need = "more_local" if local["status"] == "answered" else None
        shipped_asks = frame_asks = 0
        if need is None:
            shipped = ci.ask_loop(demos, qx, rule, max_asks=max_shipped,
                                  count_probes=False,
                                  governed_probes=False,
                                  fitted=ci.FITTED_LEGACY)
            shipped_asks = len(shipped["asks"])
            demos = _demos_after_asks(demos, shipped["asks"])
            final = shipped
            if shipped["status"] == "answered":
                need = "shipped_after_local"
        if need is None:
            frame = ci.frame_ask_loop(demos, qx, rule, max_asks=max_frame)
            frame_asks = len(frame["asks"])
            final = frame
            need = ("frame_after_local" if frame["status"] == "answered"
                    else "still_refused")
        records.append({
            "family": fam_name, "demos": d, "query": qn, "seed": seed,
            "start_status": start_status, "need": need,
            "local_asks": local_asks, "shipped_asks": shipped_asks,
            "frame_asks": frame_asks, "status": final["status"],
            "grade": _vgrade(final, qy),
            "survivors": list(final["survivors"]),   # type: ignore[arg-type]
        })
    stages: Dict[str, object] = {}
    for label, max_a in (("local", max_local),
                         ("shipped", max_shipped),
                         ("frame", max_frame)):
        s_right = s_wrong = s_refused = s_asks = 0
        for (_fam_name, _d, _qn, _seed, pairs, qx, qy, rule,
             _start) in askable:
            if label == "local":
                res = ci.local_rule_ask_loop(pairs, qx, rule,
                                             max_asks=max_a)
            elif label == "shipped":
                res = ci.ask_loop(pairs, qx, rule, max_asks=max_a,
                                  count_probes=False,
                                  governed_probes=False,
                                  fitted=ci.FITTED_LEGACY)
            else:
                res = ci.frame_ask_loop(pairs, qx, rule, max_asks=max_a)
            s_asks += len(res["asks"])
            g = _vgrade(res, qy)
            if g == "right":
                s_right += 1
            elif g == "wrong":
                s_wrong += 1
            else:
                s_refused += 1
        stages[label] = {"max_asks": max_a, "right": s_right,
                         "wrong": s_wrong, "refused": s_refused,
                         "asks": s_asks}

    def _sum(key: str) -> int:
        return sum(int(r[key]) for r in records)    # type: ignore[arg-type]

    right = sum(1 for r in records if r["grade"] == "right")
    wrong = sum(1 for r in records if r["grade"] == "wrong")
    refused = sum(1 for r in records if r["grade"] == "refused")
    local_asks = _sum("local_asks")
    shipped_asks = _sum("shipped_asks")
    frame_asks = _sum("frame_asks")
    by_demos: Dict[str, Dict[str, int]] = {}
    for d in sorted(DEMOS):
        rs = [r for r in records if r["demos"] == d]
        by_demos[str(d)] = {
            "queries": len(rs),
            "right": sum(1 for r in rs if r["grade"] == "right"),
            "wrong": sum(1 for r in rs if r["grade"] == "wrong"),
            "refused": sum(1 for r in rs if r["grade"] == "refused"),
            "asks": sum(int(r["local_asks"]) + int(r["shipped_asks"])
                        + int(r["frame_asks"]) for r in rs),
            "local_asks": sum(int(r["local_asks"]) for r in rs),
            "shipped_asks": sum(int(r["shipped_asks"]) for r in rs),
            "frame_asks": sum(int(r["frame_asks"]) for r in rs),
        }
    histogram: Dict[str, int] = {}
    for r in records:
        k = str(int(r["local_asks"]) + int(r["shipped_asks"])
                + int(r["frame_asks"]))
        histogram[k] = histogram.get(k, 0) + 1
    total = sum(baseline.values())
    refused_before = total - base_right - base_wrong
    after_right = base_right + right
    after_wrong = base_wrong + wrong
    after_refused = total - after_right - after_wrong
    return {
        "family": fam.name, "shipped": False,
        "max_local_asks": max_local, "max_shipped_asks": max_shipped,
        "max_frame_asks": max_frame,
        "queries": len(records), "baseline": baseline,
        "refused_before": refused_before, "askable": len(askable),
        "right": right, "wrong": wrong, "refused": refused,
        "asks": local_asks + shipped_asks + frame_asks,
        "local_asks": local_asks, "shipped_asks": shipped_asks,
        "frame_asks": frame_asks,
        "more_local": sum(1 for r in records
                          if r["need"] == "more_local"),
        "shipped_after_local": sum(
            1 for r in records if r["need"] == "shipped_after_local"),
        "frame_after_local": sum(
            1 for r in records if r["need"] == "frame_after_local"),
        "still_refused": sum(1 for r in records
                             if r["need"] == "still_refused"),
        "by_demos": by_demos, "ask_histogram": histogram,
        "coverage": {
            "of": total,
            "before": {"right": base_right, "wrong": base_wrong,
                       "refused": refused_before},
            "after": {"right": after_right, "wrong": after_wrong,
                      "refused": after_refused},
        },
        "stages": stages, "list": records,
    }


def count_bar_ask() -> Dict[str, object]:
    """Measure Phase 502 (``COLOUR_INDUCTION_STUDY.md`` §25): diagnose why
    the 10 ``count_bar`` in-vocabulary refusals of :func:`ask_coverage` stay
    ``unsolved`` or ``ambiguous`` under the shipped ask, and measure the
    declared count-probe ordering (``ci.count_ask_loop``) on them and on all
    147 askable in-vocabulary queries.  No shipped ask, pool, family or
    solver rule changes."""
    max_asks = 3
    baseline: Dict[str, int] = {}
    base_right = base_wrong = 0
    askable: List[Tuple] = []
    for fam_name in IN_VOCAB:
        for d in DEMOS:
            for qn in range(QUERIES):
                seed = qn + 1000 * d
                pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
                vb = ci.verdict(ci.read_task(pairs, qx,
                                             fitted=ci.FITTED_LEGACY))
                st_name = str(vb["status"])
                baseline[st_name] = baseline.get(st_name, 0) + 1
                if st_name == "answered":
                    if vb.get("answer") == qy:
                        base_right += 1
                    else:
                        base_wrong += 1
                    continue
                if st_name not in ("ambiguous", "unread"):
                    continue
                askable.append((fam_name, d, qn, seed, pairs, qx, qy, rule))

    def _colours(g: Grid, bg: int) -> List[int]:
        return sorted({v for row in g for v in row if v != bg})

    old_right = old_wrong = old_refused = old_asks = 0
    new_right = new_wrong = new_refused = new_asks = 0
    old_hist: Dict[str, int] = {}
    new_hist: Dict[str, int] = {}
    by_demos: Dict[str, Dict[str, int]] = {
        str(d): {"queries": 0, "right": 0, "wrong": 0, "refused": 0,
                 "asks": 0} for d in sorted(DEMOS)}
    two_ask: List[Dict[str, object]] = []
    refused_rows: List[Dict[str, object]] = []
    for (fam_name, d, qn, seed, pairs, qx, qy, rule) in askable:
        old = ci.ask_loop(pairs, qx, rule, max_asks=max_asks,
                          count_probes=False, governed_probes=False,
                          fitted=ci.FITTED_LEGACY)
        old_k = len(old["asks"])
        old_asks += old_k
        old_hist[str(old_k)] = old_hist.get(str(old_k), 0) + 1
        og = _vgrade(old, qy)
        if og == "right":
            old_right += 1
        elif og == "wrong":
            old_wrong += 1
        else:
            old_refused += 1
        new = ci.count_ask_loop(pairs, qx, rule, max_asks=max_asks)
        new_k = len(new["asks"])
        new_asks += new_k
        new_hist[str(new_k)] = new_hist.get(str(new_k), 0) + 1
        ng = _vgrade(new, qy)
        if ng == "right":
            new_right += 1
        elif ng == "wrong":
            new_wrong += 1
        else:
            new_refused += 1
        row = by_demos[str(d)]
        row["queries"] += 1
        row["asks"] += new_k
        row[ng] += 1
        if new_k > 1:
            two_ask.append({"family": fam_name, "demos": d, "query": qn,
                            "seed": seed, "asks": new_k, "grade": ng})
        if og != "refused":
            continue
        r0 = ci.read_task(pairs, qx, fitted=ci.FITTED_LEGACY)
        bg = int(r0["background"])
        c0 = ci.ask_choice(pairs, qx, r0, count_probes=False,
                           governed_probes=False, fitted=ci.FITTED_LEGACY)
        first_x = c0["input"]
        y0 = rule(first_x)
        info = ci._outcome_info(r0, pairs, bg)
        n_pred = sum(1 for s in r0["survivors"]
                     if info(s, first_x)[0] == y0)
        first_pool = (
            "count" if first_x in ci.count_probe_pool(pairs, qx, bg) else
            "candidate" if first_x in ci.candidate_pool(pairs, qx, bg)
            else "fallback")
        if y0 is None:
            out = ci._outcome_fn(r0, pairs, bg)
            r_after = dict(r0, survivors=[
                s for s in r0["survivors"] if out(s, first_x) is None])
        else:
            r_after = ci.read_task(pairs + [(first_x, y0)], qx,
                                   fitted=ci.FITTED_LEGACY)
        v_after = ci.verdict(r_after)
        refused_rows.append({
            "family": fam_name, "demos": d, "query": qn, "seed": seed,
            "old_status": old["status"],
            "old_asks": [{k: a[k] for k in ("input", "reply", "before",
                                             "after", "status")}
                         for a in old["asks"]],
            "old_survivors": len(old["survivors"]),
            "old_no_input": old["no_input"],
            "first_pool": first_pool,
            "first_input": ci.grid_text(first_x),
            "first_reply": None if y0 is None else ci.grid_text(y0),
            "first_probe_colours": _colours(first_x, bg),
            "query_colours": _colours(qx, bg),
            "first_predicting": n_pred,
            "first_after": v_after["status"],
            "first_after_survivors": len(r_after["survivors"]),
            "new_status": new["status"], "new_grade": ng,
            "new_asks": [{k: a[k] for k in ("input", "reply", "before",
                                             "after", "status")}
                         for a in new["asks"]],
            "new_survivors": len(new["survivors"]),
        })
    total = sum(baseline.values())
    after_right = base_right + new_right
    after_wrong = base_wrong + new_wrong
    after_refused = total - after_right - after_wrong
    return {
        "shipped": False, "max_asks": max_asks,
        "queries": total, "baseline": baseline, "askable": len(askable),
        "refused": {
            "queries": len(refused_rows),
            "right": sum(1 for r in refused_rows
                         if r["new_grade"] == "right"),
            "wrong": sum(1 for r in refused_rows
                         if r["new_grade"] == "wrong"),
            "refused": sum(1 for r in refused_rows
                           if r["new_grade"] == "refused"),
            "asks": sum(len(r["new_asks"])     # type: ignore[arg-type]
                        for r in refused_rows),
            "list": refused_rows,
        },
        "old": {"right": old_right, "wrong": old_wrong,
                "refused": old_refused, "asks": old_asks,
                "ask_histogram": old_hist},
        "new": {"right": new_right, "wrong": new_wrong,
                "refused": new_refused, "asks": new_asks,
                "by_demos": by_demos, "ask_histogram": new_hist,
                "two_ask": two_ask},
        "coverage": {
            "of": total,
            "before": {"right": base_right, "wrong": base_wrong,
                       "refused": total - base_right - base_wrong},
            "after": {"right": after_right, "wrong": after_wrong,
                      "refused": after_refused},
        },
    }



def shipping_decision(report: Optional[Dict[str, object]] = None
                      ) -> Dict[str, object]:
    """Measure Phase 503 (``COLOUR_INDUCTION_STUDY.md`` §26): apply the
    declared shipping rule to the seven measured candidates of §18–§25 and
    record the decision for each.  The count-probe ordering of §25 ships as
    the default of ``ask_choice``, ``ask_text`` and ``ask_loop``; the other
    six remain measured helpers only.  The historical blocks keep their
    explicit legacy controls (``count_probes=False``), so their figures stay
    as the record."""
    if report is None:
        report = measurements() or {}

    def _block(name: str) -> Dict[str, object]:
        v = report.get(name)
        return v if isinstance(v, dict) else {}

    def _ask_set(fams: Tuple[str, ...], legacy: bool
                 ) -> Dict[str, object]:
        right = wrong = refused = asks = 0
        hist: Dict[str, int] = {}
        by_demos: Dict[str, Dict[str, int]] = {
            str(d): {"queries": 0, "right": 0, "wrong": 0, "refused": 0,
                     "asks": 0} for d in sorted(DEMOS)}
        two_ask: List[Dict[str, object]] = []
        queries = 0
        max_pool = 0
        max_legacy_pool = 0
        for fam_name in fams:
            for d in DEMOS:
                for qn in range(QUERIES):
                    seed = qn + 1000 * d
                    pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
                    reading0 = ci.read_task(pairs, qx,
                                            fitted=ci.FITTED_LEGACY)
                    st = str(ci.verdict(reading0)["status"])
                    if st not in ("ambiguous", "unread"):
                        continue
                    bg = int(reading0["background"])
                    n_all = (len(ci.count_probe_pool(pairs, qx, bg))
                             + len(ci.candidate_pool(pairs, qx, bg))
                             + len(ci.fallback_pool(pairs, qx, bg)))
                    n_leg = (len(ci.candidate_pool(pairs, qx, bg))
                             + len(ci.fallback_pool(pairs, qx, bg)))
                    if n_all > max_pool:
                        max_pool = n_all
                    if n_leg > max_legacy_pool:
                        max_legacy_pool = n_leg
                    queries += 1
                    if legacy:
                        res = ci.ask_loop(pairs, qx, rule, max_asks=3,
                                          count_probes=False,
                                          governed_probes=False,
                                          fitted=ci.FITTED_LEGACY)
                    else:
                        res = ci.ask_loop(pairs, qx, rule, max_asks=3,
                                          governed_probes=False,
                                          fitted=ci.FITTED_LEGACY)
                    k = len(res["asks"])
                    asks += k
                    hist[str(k)] = hist.get(str(k), 0) + 1
                    g = _vgrade(res, qy)
                    if g == "right":
                        right += 1
                    elif g == "wrong":
                        wrong += 1
                    else:
                        refused += 1
                    row = by_demos[str(d)]
                    row["queries"] += 1
                    row[g] += 1
                    row["asks"] += k
                    if k > 1:
                        two_ask.append({"family": fam_name, "demos": d,
                                        "query": qn, "seed": seed,
                                        "asks": k, "grade": g})
        return {"queries": queries, "right": right, "wrong": wrong,
                "refused": refused, "asks": asks,
                "by_demos": by_demos, "ask_histogram": hist,
                "two_ask": two_ask, "max_pool": max_pool,
                "max_legacy_pool": max_legacy_pool}

    shipped = _ask_set(IN_VOCAB, legacy=False)
    shipped12 = _ask_set(IN_VOCAB[:12], legacy=False)
    legacy12 = _ask_set(IN_VOCAB[:12], legacy=True)

    fixed: List[Dict[str, object]] = []
    for fam_name, seed, d in (("mirror_h", 2001, 2),
                              ("mirror_h", 2024, 2),
                              ("recolour_by_size", 2023, 2),
                              ("recolour_by_size", 2000, 2)):
        pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
        new_choice = ci.ask_choice(pairs, qx, governed_probes=False,
                                   fitted=ci.FITTED_LEGACY)
        leg_choice = ci.ask_choice(pairs, qx, count_probes=False,
                                   governed_probes=False,
                                   fitted=ci.FITTED_LEGACY)
        cnt_choice = ci.count_ask_choice(pairs, qx)
        new_loop = ci.ask_loop(pairs, qx, rule, max_asks=3,
                               governed_probes=False,
                               fitted=ci.FITTED_LEGACY)
        leg_loop = ci.ask_loop(pairs, qx, rule, max_asks=3,
                               count_probes=False, governed_probes=False,
                               fitted=ci.FITTED_LEGACY)
        fixed.append({
            "family": fam_name, "seed": seed, "demos": d,
            "query": seed - 1000 * d,
            "legacy_input": (None if leg_choice is None
                             else ci.grid_text(leg_choice["input"])),
            "input": (None if new_choice is None
                      else ci.grid_text(new_choice["input"])),
            "legacy_separates": (None if leg_choice is None
                                 else bool(leg_choice["separates"])),
            "separates": (None if new_choice is None
                          else bool(new_choice["separates"])),
            "matches_count_ask_choice": new_choice == cnt_choice,
            "legacy_asks": [a["input"] for a in leg_loop["asks"]],
            "asks": [a["input"] for a in new_loop["asks"]],
            "legacy_replies": [a["reply"] for a in leg_loop["asks"]],
            "replies": [a["reply"] for a in new_loop["asks"]],
            "legacy_status": leg_loop["status"],
            "status": new_loop["status"],
            "legacy_grade": _vgrade(leg_loop, qy),
            "grade": _vgrade(new_loop, qy),
        })

    cb_pairs, (cb_qx, cb_qy), cb_rule = task_with_rule("count_bar", 2001, 2)
    default_choice = ci.ask_choice(cb_pairs, cb_qx, governed_probes=False,
                                   fitted=ci.FITTED_LEGACY)
    legacy_choice = ci.ask_choice(cb_pairs, cb_qx, count_probes=False,
                                  governed_probes=False,
                                  fitted=ci.FITTED_LEGACY)
    loop_one = ci.ask_loop(cb_pairs, cb_qx, cb_rule, max_asks=3,
                           governed_probes=False, fitted=ci.FITTED_LEGACY)
    loop_zero = ci.ask_loop(cb_pairs, cb_qx, cb_rule, max_asks=0,
                            governed_probes=False, fitted=ci.FITTED_LEGACY)
    loop_none = ci.ask_loop(cb_pairs, cb_qx, lambda g: None, max_asks=3,
                            governed_probes=False, fitted=ci.FITTED_LEGACY)
    rb_pairs, (rb_qx, _rb_qy), _rb_rule = task_with_rule(
        "recolour_by_size", 2023, 2)
    fb_new = ci.ask_choice(rb_pairs, rb_qx, fallback=False,
                           governed_probes=False, fitted=ci.FITTED_LEGACY)
    fb_leg = ci.ask_choice(rb_pairs, rb_qx, fallback=False,
                           count_probes=False, governed_probes=False,
                           fitted=ci.FITTED_LEGACY)
    controls: Dict[str, object] = {
        "default_choice_count_bar_2_1": (
            None if default_choice is None
            else ci.grid_text(default_choice["input"])),
        "legacy_choice_count_bar_2_1": (
            None if legacy_choice is None
            else ci.grid_text(legacy_choice["input"])),
        "default_loop_count_bar_2_1": {
            "status": loop_one["status"], "grade": _vgrade(loop_one, cb_qy),
            "asks": len(loop_one["asks"]),
            "input": loop_one["asks"][0]["input"] if loop_one["asks"] else None,
            "reply": loop_one["asks"][0]["reply"] if loop_one["asks"] else None},
        "max_asks_zero": {"status": loop_zero["status"],
                          "asks": len(loop_zero["asks"]),
                          "survivors": len(loop_zero["survivors"])},
        "no_output": {"status": loop_none["status"],
                      "asks": len(loop_none["asks"]),
                      "demonstrations": loop_none["demonstrations"]},
        "fallback_false_recolour_2023": (
            None if fb_new is None else ci.grid_text(fb_new["input"])),
        "legacy_fallback_false_recolour_2023": (
            None if fb_leg is None else ci.grid_text(fb_leg["input"])),
    }

    cba = _block("count_bar_ask")
    old = cba.get("old") if isinstance(cba.get("old"), dict) else {}
    new = cba.get("new") if isinstance(cba.get("new"), dict) else {}
    old_right = int(old.get("right", 0))
    old_wrong = int(old.get("wrong", 0))
    old_refused = int(old.get("refused", 0))
    old_asks = int(old.get("asks", 0))
    shipped_ok = (
        shipped["wrong"] == 0 and old_wrong == 0
        and shipped["right"] > old_right
        and shipped["right"] >= old_right
        and shipped["asks"] <= old_asks)
    matches_old = (
        old.get("right") == shipped["right"] - 10
        and old.get("wrong") == 0 and old.get("refused") == 10
        and old.get("asks") == 151)
    matches_new = (
        new.get("right") == shipped["right"]
        and new.get("wrong") == shipped["wrong"]
        and new.get("refused") == shipped["refused"]
        and new.get("asks") == shipped["asks"]
        and new.get("ask_histogram") == shipped["ask_histogram"])

    local = _block("local_rule_candidate")
    local_syn = local.get("synthetic") if isinstance(
        local.get("synthetic"), dict) else {}
    local_arc = local.get("arc") if isinstance(local.get("arc"), dict) else {}
    local_fits = local_arc.get("fits") if isinstance(
        local_arc.get("fits"), list) else []
    local_in = local_syn.get("in") if isinstance(
        local_syn.get("in"), dict) else {}
    lask = _block("local_rule_ask")
    lneed = _block("local_rule_ask_needs")
    lsmall = _block("local_rule_small")
    lsmall_syn = lsmall.get("synthetic") if isinstance(
        lsmall.get("synthetic"), dict) else {}
    lsmall_in = lsmall_syn.get("in") if isinstance(
        lsmall_syn.get("in"), dict) else {}
    lsmall_arc = lsmall.get("arc") if isinstance(
        lsmall.get("arc"), dict) else {}
    lsmall_fits = lsmall_arc.get("fits") if isinstance(
        lsmall_arc.get("fits"), list) else []
    lsmall_own = lsmall.get("own") if isinstance(
        lsmall.get("own"), dict) else {}
    frame = _block("frame_ask")
    ac = _block("ask_coverage")
    ac_stages = ac.get("stages") if isinstance(ac.get("stages"), dict) else {}
    ac_local = ac_stages.get("local") if isinstance(
        ac_stages.get("local"), dict) else {}
    inv = _block("invariant_refute")
    inv_syn = inv.get("synthetic") if isinstance(
        inv.get("synthetic"), dict) else {}
    inv_shipped = inv_syn.get("shipped") if isinstance(
        inv_syn.get("shipped"), dict) else {}
    inv_ref = inv_shipped.get("refined") if isinstance(
        inv_shipped.get("refined"), dict) else {}
    inv_in = inv_ref.get("in") if isinstance(inv_ref.get("in"), dict) else {}
    inv_out = inv_ref.get("out") if isinstance(inv_ref.get("out"), dict) else {}
    arc_r = _block("arc")
    arc_right = arc_r.get("right") if isinstance(
        arc_r.get("right"), list) else []
    arc_wrong = arc_r.get("wrong") if isinstance(
        arc_r.get("wrong"), list) else []
    arc_refused = arc_r.get("refused")

    if all(k in report for k in ("synthetic", "arc", "binary", "lean",
                                 "tool")):
        m = _marks(report)
        mark_info: Dict[str, object] = {
            "met": sum(m.values()), "taken": len(m),
            "missed": sorted(k for k, v in m.items() if not v)}
    else:
        mark_info = {"met": 0, "taken": 0, "missed": []}

    shipped_ask: Dict[str, object] = {
        "queries": shipped["queries"], "right": shipped["right"],
        "wrong": shipped["wrong"], "refused": shipped["refused"],
        "asks": shipped["asks"], "by_demos": shipped["by_demos"],
        "ask_histogram": shipped["ask_histogram"],
        "two_ask": shipped["two_ask"],
        "legacy": {"right": old.get("right"), "wrong": old.get("wrong"),
                   "refused": old.get("refused"), "asks": old.get("asks"),
                   "ask_histogram": old.get("ask_histogram")},
        "coverage": cba.get("coverage"),
        "set_1080": {
            "queries": shipped12["queries"],
            "shipped": {"right": shipped12["right"],
                        "wrong": shipped12["wrong"],
                        "refused": shipped12["refused"],
                        "asks": shipped12["asks"]},
            "legacy": {"right": legacy12["right"],
                       "wrong": legacy12["wrong"],
                       "refused": legacy12["refused"],
                       "asks": legacy12["asks"]}},
        "fixed": fixed,
        "controls": controls,
        "cost_bound": {
            "candidates_per_ask_max": shipped["max_pool"],
            "candidates_per_query_max": 3 * int(shipped["max_pool"]),
            "legacy_candidates_per_ask_max": shipped["max_legacy_pool"],
            "legacy_candidates_per_query_max":
                3 * int(shipped["max_legacy_pool"])},
    }

    decisions: Dict[str, Dict[str, object]] = {
        "count_probe_ordering": {
            "decision": "shipped" if shipped_ok else "not_shipped",
            "why": ("adds 10 right answers with 0 wrong, loses none and uses "
                    "149 asks against 151 on the 147 askable in-vocabulary "
                    "queries; needs no unshipped candidate and changes no "
                    "solver, ARC, family, gate or hold"),
            "right": shipped["right"], "wrong": shipped["wrong"],
            "refused": shipped["refused"], "asks": shipped["asks"],
            "legacy_right": old_right, "legacy_wrong": old_wrong,
            "legacy_refused": old_refused, "legacy_asks": old_asks,
            "matches_count_bar_ask_old": matches_old,
            "matches_count_bar_ask_new": matches_new,
            "by_demos": shipped["by_demos"],
            "ask_histogram": shipped["ask_histogram"],
            "two_ask": shipped["two_ask"],
            "coverage": cba.get("coverage"),
            "set_1080": shipped_ask["set_1080"],
            "fixed": fixed,
            "controls": controls,
            "cost_bound": shipped_ask["cost_bound"],
        },
        "local_rule_3x3": {
            "decision": "not_shipped",
            "why": ("answers 0 stored ARC tasks right (fits 1, refuses it) "
                    "and loses 31 answered in-vocabulary queries "
                    "(1,183 -> 1,152), gaining none"),
            "family": local.get("family"),
            "arc_fits": len(local_fits),
            "arc_right": len(local_arc.get("right", []))
            if isinstance(local_arc.get("right"), list) else None,
            "arc_wrong": len(local_arc.get("wrong", []))
            if isinstance(local_arc.get("wrong"), list) else None,
            "arc_refused": local_arc.get("refused"),
            "synthetic_in": local_in,
        },
        "local_rule_ask": {
            "decision": "not_shipped",
            "why": ("needs the unshipped local_rule_3x3 family; on the 147 "
                    "askable in-vocabulary queries the local stage answers "
                    "5 right in 10 asks against the shipped ask's 137 in 151, "
                    "adding no coverage"),
            "queries": lask.get("queries"), "unread": lask.get("unread"),
            "right": lask.get("right"), "wrong": lask.get("wrong"),
            "refused": lask.get("refused"), "asks": lask.get("asks"),
            "stage_local": {"right": ac_local.get("right"),
                            "asks": ac_local.get("asks")},
        },
        "local_rule_small": {
            "decision": "not_shipped",
            "why": ("fits 0 stored ARC tasks, loses 11 answered "
                    "in-vocabulary queries (1,183 -> 1,172), and its own "
                    "fits are 5 right, 11 wrong, 4 unread"),
            "family": lsmall.get("family"),
            "arc_fits": len(lsmall_fits),
            "synthetic_in": lsmall_in,
            "own": lsmall_own,
        },
        "frame_ask": {
            "decision": "not_shipped",
            "why": ("needs unshipped local_rule_3x3; 0 answers on the 147 "
                    "askable in-vocabulary queries (frame stage 0 right, "
                    "0 asks); its 3 frame answers of §22 rest on the "
                    "unshipped candidate"),
            "queries": frame.get("queries"), "right": frame.get("right"),
            "wrong": frame.get("wrong"), "asks": frame.get("asks"),
            "frame_asks": frame.get("frame_asks"),
        },
        "invariant_refute": {
            "decision": "not_shipped",
            "why": ("with the shipped fitted set it keeps in-vocabulary right "
                    "unchanged (1,183) and turns 1 out-of-vocabulary refusal "
                    "into 1 wrong answer; fails 0 wrong"),
            "prior_decision": inv.get("decision"),
            "refined_in": inv_in, "refined_out": inv_out,
        },
        "ask_coverage": {
            "decision": "not_shipped",
            "why": ("answers the same 137 right queries as the shipped ask "
                    "alone in 5 more asks (156 against 151), no coverage "
                    "gain; superseded by the shipped count-probe ordering "
                    "(147 right in 149 asks)"),
            "right": ac.get("right"), "wrong": ac.get("wrong"),
            "asks": ac.get("asks"),
            "queries": ac.get("queries"),
            "stage_shipped": (ac_stages.get("shipped")
                              if isinstance(ac_stages.get("shipped"), dict)
                              else {}),
            "coverage": ac.get("coverage"),
        },
    }

    return {
        "rule": ("ship only if adds at least 1 right answer with 0 wrong, "
                 "loses no right answer, uses no more asks on the same "
                 "askable set, needs no unshipped candidate, changes no "
                 "stored ARC or solver tally, family, operator, chain, gate, "
                 "hold or iron catch test, and keeps the stored blocks"),
        "taken": "2026-12-24",
        "candidates": 7,
        "shipped": ["count_probe_ordering"],
        "not_shipped": ["local_rule_3x3", "local_rule_ask",
                        "local_rule_small", "frame_ask",
                        "invariant_refute", "ask_coverage"],
        "decisions": decisions,
        "shipped_ask": shipped_ask,
        "controls": {
            "fitted_families": len(ci.FITTED_LEGACY),
            "operators": len(ci.operators()),
            "chain_steps": len(ci.chain_steps()),
            "candidate_fitted_out": ci.CANDIDATE_FITTED not in ci.FITTED_LEGACY,
            "candidate_small_out": ci.CANDIDATE_SMALL not in ci.FITTED_LEGACY,
            "arc": {"right": len(arc_right), "wrong": len(arc_wrong),
                    "refused": arc_refused},
            "marks": mark_info,
        },
    }

def governed_refusals() -> Dict[str, object]:
    """Measure Phase 504 (``COLOUR_INDUCTION_STUDY.md`` §27): the 20
    governed in-vocabulary refusals left after Phase 503 — 15 ``untested``
    and 5 ``unsolved`` — under the candidate family ``CANDIDATE_HALF``
    (``half_logic_zero``) and the readable fitted probe loop, alone and
    together.  Nothing is shipped; the shipped tallies and stored blocks
    stay as Phase 503."""
    fitted_half = ci.FITTED_LEGACY + (ci.CANDIDATE_HALF,)
    base: Dict[Tuple[str, int, int], Dict[str, object]] = {}
    base_in: Dict[str, int] = {"queries": 0, "right": 0, "wrong": 0,
                               "refused": 0}
    base_out: Dict[str, int] = {"queries": 0, "right": 0, "wrong": 0,
                                "refused": 0}
    governed_raw: List[Dict[str, object]] = []
    for fam_name in IN_VOCAB + OUT_VOCAB:
        side = "in" if fam_name in IN_VOCAB else "out"
        for d in DEMOS:
            for qn in range(QUERIES):
                seed = qn + 1000 * d
                pairs, (qx, qy), _rule = task_with_rule(fam_name, seed, d)
                v = ci.verdict(ci.read_task(pairs, qx,
                                            fitted=ci.FITTED_LEGACY))
                g = _vgrade(v, qy)
                key = (fam_name, d, qn)
                base[key] = {"status": v["status"], "grade": g,
                             "side": side, "seed": seed}
                tally = base_in if side == "in" else base_out
                tally["queries"] += 1
                tally[g] += 1
                if side == "in" and v["status"] in ("untested",
                                                     "unsolved"):
                    governed_raw.append({
                        "family": fam_name, "demos": d, "query": qn,
                        "seed": seed, "status": v["status"],
                        "survivors": list(v.get("survivors", [])),
                    })

    cand: Dict[Tuple[str, int, int], Dict[str, object]] = {}
    cand_in: Dict[str, int] = {"queries": 0, "right": 0, "wrong": 0,
                               "refused": 0}
    cand_out: Dict[str, int] = {"queries": 0, "right": 0, "wrong": 0,
                                "refused": 0}
    changed_rows = 0
    for fam_name in IN_VOCAB + OUT_VOCAB:
        side = "in" if fam_name in IN_VOCAB else "out"
        for d in DEMOS:
            for qn in range(QUERIES):
                seed = qn + 1000 * d
                pairs, (qx, qy), _rule = task_with_rule(fam_name, seed, d)
                v = ci.verdict(ci.read_task(pairs, qx,
                                            fitted=fitted_half))
                g = _vgrade(v, qy)
                key = (fam_name, d, qn)
                cand[key] = {
                    "status": v["status"], "grade": g,
                    "survivors": list(v.get("survivors", [])),
                    "tested": list(v.get("tested", [])),
                    "answer": v.get("answer"),
                }
                tally = cand_in if side == "in" else cand_out
                tally["queries"] += 1
                tally[g] += 1
                b = base[key]
                if (v["status"], g) != (b["status"], b["grade"]):
                    changed_rows += 1

    arc_cand: Dict[str, int] = {"queries": 0, "right": 0, "wrong": 0,
                                "refused": 0}
    for name in ci.arc_names():
        task = ci.arc_task(name)
        if task is None:
            continue
        pairs = [(ci._g(p["input"]), ci._g(p["output"]))
                 for p in task["train"]]
        grades: List[str] = []
        for t in task["test"]:
            q = ci._g(t["input"])
            want = ci._g(t["output"]) if "output" in t else None
            v = ci.verdict(ci.read_task(pairs, q, fitted=fitted_half))
            if v["status"] != "answered":
                grades.append("refused")
            elif v.get("answer") == want:
                grades.append("right")
            else:
                grades.append("wrong")
        st = ("wrong" if "wrong" in grades else
              "right" if grades and all(gr == "right" for gr in grades)
              else "refused")
        arc_cand["queries"] += 1
        arc_cand[st] += 1

    shipped_arc: Dict[str, int] = {"right": 0, "wrong": 0, "refused": 0}
    for name in ci.arc_names():
        task = ci.arc_task(name)
        if task is None:
            continue
        st = ci.arc_solve(task)["status"]
        shipped_arc[st] += 1

    def _tally(rows: List[Dict[str, object]]) -> Dict[str, int]:
        return {
            "queries": len(rows),
            "right": sum(1 for r in rows if r["grade"] == "right"),
            "wrong": sum(1 for r in rows if r["grade"] == "wrong"),
            "refused": sum(1 for r in rows if r["grade"] == "refused"),
            "asks": sum(int(r["asks"]) for r in rows),
        }

    governed_rows: List[Dict[str, object]] = []
    by_family: Dict[str, Dict[str, int]] = {}
    for r in governed_raw:
        governed_rows.append({k: r[k] for k in (
            "family", "demos", "query", "seed", "status", "survivors")})
        bf = by_family.setdefault(str(r["family"]),
                                  {"untested": 0, "unsolved": 0})
        bf[str(r["status"])] += 1

    probe_task: Dict[Tuple[str, int, int], Tuple] = {}
    probe_rows: List[Dict[str, object]] = []
    for r0 in governed_raw:
        fam_name = str(r0["family"])
        d = int(r0["demos"])
        qn = int(r0["query"])
        seed = int(r0["seed"])
        start = str(r0["status"])
        pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
        key = (fam_name, d, qn)
        probe_task[key] = (pairs, qx, qy, rule)
        if start == "untested":
            res = ci.governed_ask_loop(pairs, qx, rule,
                                       fitted=ci.FITTED_LEGACY)
            status = str(res["status"])
            grade = _vgrade(res, qy)
            asks_list = [{k: a[k] for k in ("input", "reply", "before",
                                             "after", "status")}
                         for a in res["asks"]]
        else:
            status = start
            grade = "refused"
            asks_list = []
        probe_rows.append({
            "family": fam_name, "demos": d, "query": qn, "seed": seed,
            "start_status": start, "status": status, "grade": grade,
            "asks": len(asks_list), "probes": asks_list,
        })
    probe_governed = _tally(probe_rows)
    probe_untested = _tally([r for r in probe_rows
                             if r["start_status"] == "untested"])
    probe_unsolved = _tally([r for r in probe_rows
                             if r["start_status"] == "unsolved"])
    pin_right = base_in["right"] + probe_untested["right"]
    pin_wrong = base_in["wrong"] + probe_untested["wrong"]
    probe_in = {
        "queries": base_in["queries"], "right": pin_right,
        "wrong": pin_wrong,
        "refused": base_in["queries"] - pin_right - pin_wrong,
        "asks": probe_untested["asks"],
    }

    out_untested = [k for k, info in base.items()
                    if info["side"] == "out"
                    and info["status"] == "untested"]
    probe_out_right = probe_out_wrong = probe_out_asks = 0
    out_loop_base_right = out_loop_base_wrong = 0
    for key in out_untested:
        fam_name, d, qn = key
        seed = qn + 1000 * d
        pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
        res = ci.governed_ask_loop(pairs, qx, rule,
                                   fitted=ci.FITTED_LEGACY)
        g = _vgrade(res, qy)
        if g == "right":
            probe_out_right += 1
        elif g == "wrong":
            probe_out_wrong += 1
        probe_out_asks += len(res["asks"])
        if base[key]["grade"] == "right":
            out_loop_base_right += 1
        elif base[key]["grade"] == "wrong":
            out_loop_base_wrong += 1
    pout_right = base_out["right"] - out_loop_base_right + probe_out_right
    pout_wrong = base_out["wrong"] - out_loop_base_wrong + probe_out_wrong
    probe_out = {
        "queries": base_out["queries"], "right": pout_right,
        "wrong": pout_wrong,
        "refused": base_out["queries"] - pout_right - pout_wrong,
        "asks": probe_out_asks,
    }

    cand_untested_in = [k for k, info in base.items()
                        if info["side"] == "in"
                        and cand[k]["status"] == "untested"]
    comb_in_res: Dict[Tuple[str, int, int], Dict[str, object]] = {}
    comb_loop_right = comb_loop_wrong = comb_loop_asks = 0
    comb_base_right = comb_base_wrong = 0
    for key in cand_untested_in:
        fam_name, d, qn = key
        seed = qn + 1000 * d
        pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
        res = ci.governed_ask_loop(pairs, qx, rule, fitted=fitted_half)
        comb_in_res[key] = res
        g = _vgrade(res, qy)
        if g == "right":
            comb_loop_right += 1
        elif g == "wrong":
            comb_loop_wrong += 1
        comb_loop_asks += len(res["asks"])
        if cand[key]["grade"] == "right":
            comb_base_right += 1
        elif cand[key]["grade"] == "wrong":
            comb_base_wrong += 1
    comb_in_right = cand_in["right"] - comb_base_right + comb_loop_right
    comb_in_wrong = cand_in["wrong"] - comb_base_wrong + comb_loop_wrong
    combined_in = {
        "queries": cand_in["queries"], "right": comb_in_right,
        "wrong": comb_in_wrong,
        "refused": cand_in["queries"] - comb_in_right - comb_in_wrong,
        "asks": comb_loop_asks,
    }

    cand_untested_out = [k for k, info in base.items()
                         if info["side"] == "out"
                         and cand[k]["status"] == "untested"]
    cout_right = cout_wrong = cout_asks = 0
    out_comb_base_right = out_comb_base_wrong = 0
    for key in cand_untested_out:
        fam_name, d, qn = key
        seed = qn + 1000 * d
        pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
        res = ci.governed_ask_loop(pairs, qx, rule, fitted=fitted_half)
        g = _vgrade(res, qy)
        if g == "right":
            cout_right += 1
        elif g == "wrong":
            cout_wrong += 1
        cout_asks += len(res["asks"])
        if cand[key]["grade"] == "right":
            out_comb_base_right += 1
        elif cand[key]["grade"] == "wrong":
            out_comb_base_wrong += 1
    combined_out_right = (cand_out["right"] - out_comb_base_right
                          + cout_right)
    combined_out_wrong = (cand_out["wrong"] - out_comb_base_wrong
                          + cout_wrong)
    combined_out = {
        "queries": cand_out["queries"], "right": combined_out_right,
        "wrong": combined_out_wrong,
        "refused": cand_out["queries"] - combined_out_right
        - combined_out_wrong,
        "asks": cout_asks,
    }

    combined_rows: List[Dict[str, object]] = []
    for r0 in governed_raw:
        fam_name = str(r0["family"])
        d = int(r0["demos"])
        qn = int(r0["query"])
        seed = int(r0["seed"])
        start = str(r0["status"])
        key = (fam_name, d, qn)
        pairs, qx, qy, rule = probe_task[key]
        cinfo = cand[key]
        if cinfo["status"] == "untested":
            res = comb_in_res.get(key)
            if res is None:
                res = ci.governed_ask_loop(pairs, qx, rule,
                                           fitted=fitted_half)
            status = str(res["status"])
            grade = _vgrade(res, qy)
            asks_list = [{k: a[k] for k in ("input", "reply", "before",
                                             "after", "status")}
                         for a in res["asks"]]
        elif cinfo["status"] == "answered":
            status = "answered"
            grade = str(cinfo["grade"])
            asks_list = []
        else:
            status = str(cinfo["status"])
            grade = "refused"
            asks_list = []
        combined_rows.append({
            "family": fam_name, "demos": d, "query": qn, "seed": seed,
            "start_status": start, "status": status, "grade": grade,
            "asks": len(asks_list), "probes": asks_list,
        })
    combined_governed = dict(_tally(combined_rows))
    combined_governed["rows"] = combined_rows

    cand_governed_rows: List[Dict[str, object]] = []
    for r0 in governed_raw:
        fam_name = str(r0["family"])
        d = int(r0["demos"])
        qn = int(r0["query"])
        seed = int(r0["seed"])
        cinfo = cand[(fam_name, d, qn)]
        cand_governed_rows.append({
            "family": fam_name, "demos": d, "query": qn, "seed": seed,
            "start_status": r0["status"], "status": cinfo["status"],
            "grade": cinfo["grade"], "asks": 0,
        })
    cand_governed = {
        "queries": len(cand_governed_rows),
        "right": sum(1 for r in cand_governed_rows
                     if r["grade"] == "right"),
        "wrong": sum(1 for r in cand_governed_rows
                     if r["grade"] == "wrong"),
        "refused": sum(1 for r in cand_governed_rows
                       if r["grade"] == "refused"),
        "asks": 0,
    }
    cand_untested_rows = [r for r in cand_governed_rows
                          if r["start_status"] == "untested"]
    cand_unsolved_rows = [r for r in cand_governed_rows
                          if r["start_status"] == "unsolved"]
    cand_unsolved_out: List[Dict[str, object]] = []
    for r0 in cand_unsolved_rows:
        fam_name = str(r0["family"])
        d = int(r0["demos"])
        qn = int(r0["query"])
        seed = int(r0["seed"])
        cinfo = cand[(fam_name, d, qn)]
        cand_unsolved_out.append({
            "family": fam_name, "demos": d, "query": qn, "seed": seed,
            "survivors": cinfo["survivors"],
            "tested": cinfo["tested"],
        })

    fp_pairs, (fp_qx, fp_qy), fp_rule = task_with_rule(
        "colour_map", 2005, 2)
    fp_reading = ci.read_task(fp_pairs, fp_qx, fitted=ci.FITTED_LEGACY)
    fp_choice = ci.governed_ask_choice(fp_pairs, fp_qx,
                                       reading=fp_reading,
                                       fitted=ci.FITTED_LEGACY)
    fp_x = fp_choice["input"] if fp_choice is not None else None
    fp_y = fp_rule(fp_x) if fp_x is not None else None
    fp_loop = (ci.governed_ask_loop(fp_pairs, fp_qx, fp_rule,
                                    fitted=ci.FITTED_LEGACY)
               if fp_choice is not None else None)
    first_probe = {
        "family": "colour_map", "demos": 2, "query": 5,
        "choice": None if fp_choice is None else {
            "input": ci.grid_text(fp_x),
            "survivors": fp_choice["survivors"],
            "reads": fp_choice["reads"]},
        "input": ci.grid_text(fp_x),
        "reply": None if fp_y is None else ci.grid_text(fp_y),
        "status": None if fp_loop is None else fp_loop["status"],
        "asks": 0 if fp_loop is None else len(fp_loop["asks"]),
    }

    hl_pairs, (hl_qx, hl_qy), hl_rule = task_with_rule(
        "half_logic", 2025, 2)
    hl_reading = ci.read_task(hl_pairs, hl_qx, fitted=fitted_half)
    hl_v = ci.verdict(hl_reading)
    hl_choice = ci.governed_ask_choice(hl_pairs, hl_qx, hl_reading,
                                       fitted=fitted_half)
    hl_x = hl_choice["input"] if hl_choice is not None else None
    hl_y = hl_rule(hl_x) if hl_x is not None else None
    half_2_25 = {
        "survivors": list(hl_v.get("survivors", [])),
        "start_status": hl_v["status"],
        "choice": None if hl_choice is None else {
            "input": ci.grid_text(hl_x),
            "survivors": hl_choice["survivors"],
            "reads": hl_choice["reads"]},
        "reply": None if hl_y is None else ci.grid_text(hl_y),
    }

    loop0 = ci.governed_ask_loop(fp_pairs, fp_qx, fp_rule, max_asks=0,
                                 fitted=ci.FITTED_LEGACY)
    loopn = ci.governed_ask_loop(fp_pairs, fp_qx, lambda g: None,
                                 fitted=ci.FITTED_LEGACY)
    max_asks_0 = {"status": loop0["status"],
                  "asks": len(loop0["asks"]),
                  "no_input": loop0["no_input"]}
    no_output = {
        "status": loopn["status"], "asks": len(loopn["asks"]),
        "reply": loopn["asks"][0]["reply"] if loopn["asks"] else None,
        "demonstrations": loopn["demonstrations"],
    }

    def_right = def_wrong = def_refused = def_asks = 0
    for r0 in governed_raw:
        fam_name = str(r0["family"])
        d = int(r0["demos"])
        qn = int(r0["query"])
        pairs, qx, qy, rule = probe_task[(fam_name, d, qn)]
        res = ci.ask_loop(pairs, qx, rule, max_asks=3,
                          governed_probes=False, fitted=ci.FITTED_LEGACY)
        g = _vgrade(res, qy)
        if g == "right":
            def_right += 1
        elif g == "wrong":
            def_wrong += 1
        else:
            def_refused += 1
        def_asks += len(res["asks"])
    default_ask_loop = {"right": def_right, "wrong": def_wrong,
                        "refused": def_refused, "asks": def_asks}

    h7_pairs, (h7_qx, _h7_qy), _h7_rule = task_with_rule(
        "half_logic", 2007, 2)
    h7_bg = ci.background(h7_pairs, h7_qx)
    h7_table = ci.CANDIDATE_HALF.fit(h7_pairs, h7_bg)
    h7_keys = ([] if not isinstance(h7_table, dict) else
               [list(k) for k in sorted(h7_table)])
    even_split = ci._split_zero(((1, 0), (0, 1))) is not None
    nonuniform_split = ci._split_zero(((1, 0, 2), (0, 1, 2))) is not None
    m_table = ci.CANDIDATE_HALF.fit([(((0, 9, 0),), ((0,),))], 7)
    m_out, m_unread = ci.CANDIDATE_HALF.apply(
        m_table, ((0, 9, 1),), 7)
    missing_unread = m_unread[0] if m_unread else None
    candidate_math = {
        "names": [f.name for f in ci.FITTED_LEGACY],
        "keys": h7_keys,
        "even_split": even_split,
        "nonuniform_split": nonuniform_split,
        "missing_unread": missing_unread,
    }

    return {
        "shipped": False,
        "candidate": ci.CANDIDATE_HALF.name,
        "fitted": len(ci.FITTED_LEGACY),
        "operators": len(ci.operators()),
        "chain_steps": len(ci.chain_steps()),
        "governed": {
            "queries": len(governed_rows),
            "untested": sum(1 for r in governed_rows
                            if r["status"] == "untested"),
            "unsolved": sum(1 for r in governed_rows
                            if r["status"] == "unsolved"),
            "by_family": by_family,
            "rows": governed_rows,
        },
        "candidate_only": {
            "on_governed": cand_governed,
            "on_unsolved": {
                "queries": len(cand_unsolved_out),
                "right": sum(1 for r in cand_unsolved_rows
                             if r["grade"] == "right"),
                "wrong": sum(1 for r in cand_unsolved_rows
                             if r["grade"] == "wrong"),
                "refused": sum(1 for r in cand_unsolved_rows
                               if r["grade"] == "refused"),
                "rows": cand_unsolved_out,
            },
            "on_untested": {
                "queries": len(cand_untested_rows),
                "right": sum(1 for r in cand_untested_rows
                             if r["grade"] == "right"),
                "wrong": sum(1 for r in cand_untested_rows
                             if r["grade"] == "wrong"),
                "refused": sum(1 for r in cand_untested_rows
                               if r["grade"] == "refused"),
                "asks": 0,
            },
            "in_vocab": cand_in,
            "outside": cand_out,
            "arc": arc_cand,
            "changed_rows": changed_rows,
        },
        "probe_only": {
            "on_governed": probe_governed,
            "on_untested": probe_untested,
            "on_unsolved": probe_unsolved,
            "in_vocab": probe_in,
            "outside": probe_out,
            "rows": probe_rows,
        },
        "combined": {
            "on_governed": combined_governed,
            "in_vocab": combined_in,
            "outside": combined_out,
            "arc": {"queries": arc_cand["queries"],
                    "right": arc_cand["right"],
                    "wrong": arc_cand["wrong"],
                    "refused": arc_cand["refused"], "probes": 0},
        },
        "controls": {
            "first_probe": first_probe,
            "half_logic_2_25": half_2_25,
            "max_asks_0": max_asks_0,
            "no_output": no_output,
            "default_ask_loop": default_ask_loop,
            "shipped_in_vocab": {"right": base_in["right"],
                                  "wrong": base_in["wrong"],
                                  "refused": base_in["refused"]},
            "shipped_outside": {"right": base_out["right"],
                                 "wrong": base_out["wrong"],
                                 "refused": base_out["refused"]},
            "shipped_arc": shipped_arc,
            "candidate_math": candidate_math,
        },
    }


# ── binary tasks unchanged ─────────────────────────────────────────────────

def _binary_arg(name: str, q: int) -> str:
    demos = [pk.sample(name, 5000 * q + i) for i in range(3)]
    x, _y = pk.sample(name, 5000 * q + 999)
    return (" ; ".join(f"{pk.grid_text(a)} -> {pk.grid_text(b)}"
                       for a, b in demos) + f" ? {pk.grid_text(x)}")


def binary() -> Dict[str, object]:
    from ..runtime.toolbox import run_tool
    names = sorted(pk.FAMILIES)
    same_router = same_tool = 0
    routed_to_colour = 0
    differ: List[str] = []
    for q in range(BINARY_QUERIES):
        name = names[q % len(names)]
        arg = _binary_arg(name, q // len(names))
        pairs, query, _ = ci.parse_task(arg)
        if pairs is not None and ci.is_colour_task(pairs, query):
            routed_to_colour += 1
        ok0, _t0, f0 = pk.induce_text(arg)
        ok1, _t1, f1 = ci.induce_tool_text(arg)
        t = run_tool(f"tool induce {arg}")
        want = (ok0, f0.get("status"), f0.get("answer"))
        if (ok1, f1.get("status"), f1.get("answer")) == want:
            same_router += 1
        if (t.ok, t.figures.get("status"), t.figures.get("answer")) == want:
            same_tool += 1
        else:
            differ.append(f"{name}/{q}")
    return {"queries": BINARY_QUERIES, "same_router": same_router,
            "same_tool": same_tool, "routed_to_colour": routed_to_colour,
            "differ": differ[:20]}


# ── Lean and the tool ──────────────────────────────────────────────────────

def _lean() -> Dict[str, object]:
    from ..constants import LEAN_HOLDING_DIR, lean_file
    path = lean_file(ci.LEAN_FILE)
    present = path.is_file()
    text = path.read_text(encoding="utf-8") if present else ""
    found = [t for t in ci.LEAN_THEOREMS if f"theorem {t}" in text]
    return {"file": ci.LEAN_FILE, "present": present,
            "declared": len(ci.LEAN_THEOREMS), "theorems": len(found),
            "sorry": text.count("sorry"),
            "held": present and LEAN_HOLDING_DIR in path.parents}


def _tool() -> Dict[str, object]:
    from ..runtime.toolbox import run_tool
    c = run_tool(TOOL_COLOUR)
    a = run_tool(TOOL_ARC)
    return {"colour_ok": c.ok, "colour_solver": c.figures.get("solver"),
            "colour_answer": c.figures.get("answer"),
            "arc_ok": a.ok, "arc_status": a.figures.get("status")}


def governed_shipping(report: Optional[Dict[str, object]] = None
                      ) -> Dict[str, object]:
    """Measure Phase 505 (``COLOUR_INDUCTION_STUDY.md`` §28): apply the
    declared shipping rule to the two measured candidates of §27 — the
    zero-off half family ``half_logic_zero`` and the readable fitted probe —
    and record the decision for each.  Both ship: ``FITTED`` grows to 10
    families with ``half_logic_zero`` and ``ask_choice``/``ask_text``/
    ``ask_loop`` gain the ``governed_probes=True`` probe path; the historical
    blocks keep their legacy controls (``FITTED_LEGACY`` and
    ``governed_probes=False``)."""
    if report is None:
        report = measurements() or {}

    def _block(name: str) -> Dict[str, object]:
        v = report.get(name)
        return v if isinstance(v, dict) else {}

    syn = _block("synthetic")
    totals = syn.get("totals") if isinstance(syn.get("totals"), dict) else {}
    shipped = (totals.get("shipped")
               if isinstance(totals.get("shipped"), dict) else {})
    shipped_in = (shipped.get("in")
                  if isinstance(shipped.get("in"), dict) else {})
    shipped_out = (shipped.get("out")
                   if isinstance(shipped.get("out"), dict) else {})
    gov = _block("governed_refusals")
    g_ctrl = (gov.get("controls")
              if isinstance(gov.get("controls"), dict) else {})
    cand = (gov.get("candidate_only")
            if isinstance(gov.get("candidate_only"), dict) else {})
    probe = (gov.get("probe_only")
             if isinstance(gov.get("probe_only"), dict) else {})
    comb = (gov.get("combined")
            if isinstance(gov.get("combined"), dict) else {})
    legacy_in = (g_ctrl.get("shipped_in_vocab")
                 if isinstance(g_ctrl.get("shipped_in_vocab"), dict)
                 else {})
    legacy_out = (g_ctrl.get("shipped_outside")
                  if isinstance(g_ctrl.get("shipped_outside"), dict)
                  else {})
    legacy_arc = (g_ctrl.get("shipped_arc")
                  if isinstance(g_ctrl.get("shipped_arc"), dict) else {})
    default_ask_20 = (g_ctrl.get("default_ask_loop")
                      if isinstance(g_ctrl.get("default_ask_loop"), dict)
                      else {})
    cand_in = (cand.get("in_vocab")
               if isinstance(cand.get("in_vocab"), dict) else {})
    cand_out = (cand.get("outside")
                if isinstance(cand.get("outside"), dict) else {})
    cand_arc = (cand.get("arc") if isinstance(cand.get("arc"), dict)
                else {})
    cand_unsolved = (cand.get("on_unsolved")
                     if isinstance(cand.get("on_unsolved"), dict) else {})
    cand_untested = (cand.get("on_untested")
                     if isinstance(cand.get("on_untested"), dict) else {})
    cand_governed = (cand.get("on_governed")
                     if isinstance(cand.get("on_governed"), dict) else {})
    probe_untested = (probe.get("on_untested")
                      if isinstance(probe.get("on_untested"), dict)
                      else {})
    comb_governed = (comb.get("on_governed")
                     if isinstance(comb.get("on_governed"), dict) else {})
    sd = _block("shipping_decision")
    sd_ask = (sd.get("shipped_ask")
              if isinstance(sd.get("shipped_ask"), dict) else {})
    askable = {
        "queries": int(sd_ask.get("queries", 0)),
        "right": int(sd_ask.get("right", 0)),
        "wrong": int(sd_ask.get("wrong", 0)),
        "refused": int(sd_ask.get("refused", 0)),
        "asks": int(sd_ask.get("asks", 0)),
    }
    askable_hist = (sd_ask.get("ask_histogram")
                    if isinstance(sd_ask.get("ask_histogram"), dict)
                    else {})
    two_ask = (sd_ask.get("two_ask")
               if isinstance(sd_ask.get("two_ask"), list) else [])

    # the full shipped ask over the 450 outside queries (cheap: 91 asks)
    out_q = out_r = out_w = out_f = out_a = 0
    out_hist: Dict[str, int] = {}
    for fam_name in OUT_VOCAB:
        for d in DEMOS:
            for qn in range(QUERIES):
                seed = qn + 1000 * d
                pairs, (qx, qy), rule = task_with_rule(fam_name, seed, d)
                v = ci.verdict(ci.read_task(pairs, qx))
                st = str(v["status"])
                out_q += 1
                if st in ("ambiguous", "unread", "untested"):
                    res = ci.ask_loop(pairs, qx, rule, max_asks=3)
                    k = len(res["asks"])
                    out_a += k
                    hk = str(k)
                    out_hist[hk] = out_hist.get(hk, 0) + 1
                    g = _vgrade(res, qy)
                else:
                    g = _vgrade(v, qy)
                if g == "right":
                    out_r += 1
                elif g == "wrong":
                    out_w += 1
                else:
                    out_f += 1
    full_ask_out: Dict[str, object] = {
        "queries": out_q, "right": out_r, "wrong": out_w,
        "refused": out_f, "asks": out_a,
        "ask_histogram": out_hist,
    }

    # the full shipped ask over the 1,350 in-vocabulary queries, composed
    # from the measured solver, askable and governed parts
    full_right = (int(shipped_in.get("right", 0)) + askable["right"]
                  + int(probe_untested.get("right", 0)))
    full_wrong = (int(shipped_in.get("wrong", 0)) + askable["wrong"]
                  + int(probe_untested.get("wrong", 0)))
    full_q = int(shipped_in.get("queries", 1350))
    full_refused = full_q - full_right - full_wrong
    full_asks = askable["asks"] + int(probe_untested.get("asks", 0))
    full_hist: Dict[str, int] = {str(k): int(v)
                                 for k, v in askable_hist.items()}
    if int(probe_untested.get("asks", 0)) == int(
            probe_untested.get("queries", 0)):
        n1 = int(probe_untested.get("queries", 0))
        if n1:
            full_hist["1"] = full_hist.get("1", 0) + n1
    full_ask_in: Dict[str, object] = {
        "queries": full_q, "right": full_right, "wrong": full_wrong,
        "refused": full_refused, "asks": full_asks,
        "ask_histogram": full_hist,
    }

    # fixed controls on the shipped machine
    fp_pairs, (fp_qx, fp_qy), fp_rule = task_with_rule(
        "colour_map", 2005, 2)
    fp_reading = ci.read_task(fp_pairs, fp_qx)
    fp_v = ci.verdict(fp_reading)
    fp_choice = ci.ask_choice(fp_pairs, fp_qx, fp_reading)
    fp_loop = ci.ask_loop(fp_pairs, fp_qx, fp_rule, max_asks=3)
    fp_ask = fp_loop["asks"][0] if fp_loop["asks"] else {}
    colour_map_2_5: Dict[str, object] = {
        "status": fp_v["status"],
        "choice": None if fp_choice is None else {
            "input": ci.grid_text(fp_choice["input"]),
            "survivors": fp_choice["survivors"],
            "reads": fp_choice["reads"]},
        "separates": None if fp_choice is None
        else bool(fp_choice["separates"]),
        "governed": None if fp_choice is None
        else bool(fp_choice.get("governed")),
        "grade": _vgrade(fp_loop, fp_qy),
        "asks": len(fp_loop["asks"]),
        "input": fp_ask.get("input"), "reply": fp_ask.get("reply"),
    }

    h7_pairs, (h7_qx, h7_qy), h7_rule = task_with_rule(
        "half_logic", 2007, 2)
    h7_reading = ci.read_task(h7_pairs, h7_qx)
    h7_v = ci.verdict(h7_reading)
    h7_loop = ci.ask_loop(h7_pairs, h7_qx, h7_rule, max_asks=3)
    half_logic_2_7: Dict[str, object] = {
        "status": h7_v["status"],
        "tested": list(h7_v.get("tested", [])),
        "grade": _vgrade(h7_loop, h7_qy),
        "asks": len(h7_loop["asks"]),
    }

    h25_pairs, (h25_qx, h25_qy), h25_rule = task_with_rule(
        "half_logic", 2025, 2)
    h25_reading = ci.read_task(h25_pairs, h25_qx)
    h25_v = ci.verdict(h25_reading)
    h25_choice = ci.ask_choice(h25_pairs, h25_qx, h25_reading)
    h25_loop = ci.ask_loop(h25_pairs, h25_qx, h25_rule, max_asks=3)
    h25_ask = h25_loop["asks"][0] if h25_loop["asks"] else {}
    half_logic_2_25: Dict[str, object] = {
        "survivors": list(h25_v.get("survivors", [])),
        "status": h25_v["status"],
        "choice": None if h25_choice is None else {
            "input": ci.grid_text(h25_choice["input"]),
            "survivors": h25_choice["survivors"],
            "reads": h25_choice["reads"]},
        "separates": None if h25_choice is None
        else bool(h25_choice["separates"]),
        "governed": None if h25_choice is None
        else bool(h25_choice.get("governed")),
        "grade": _vgrade(h25_loop, h25_qy),
        "asks": len(h25_loop["asks"]),
        "input": h25_ask.get("input"), "reply": h25_ask.get("reply"),
    }

    loop0 = ci.ask_loop(fp_pairs, fp_qx, fp_rule, max_asks=0)
    loopn = ci.ask_loop(fp_pairs, fp_qx, lambda g: None, max_asks=3)
    max_asks_0 = {"status": loop0["status"],
                  "asks": len(loop0["asks"]),
                  "no_input": bool(loop0["no_input"])}
    ln_ask = loopn["asks"][0] if loopn["asks"] else {}
    no_output = {"status": loopn["status"],
                 "asks": len(loopn["asks"]),
                 "reply": ln_ask.get("reply"),
                 "demonstrations": loopn["demonstrations"]}

    ok_t, text_t, fig_t = ci.induce_colour_text(fp_pairs, fp_qx)
    tool_untested: Dict[str, object] = {
        "family": "colour_map", "demos": 2, "query": 5,
        "status": fig_t.get("status"), "ask": fig_t.get("ask"),
        "ask_separates": fig_t.get("ask_separates"),
        "names_input": "give the output for " in str(text_t),
    }
    from ..runtime import colour_question as cq
    qrec = cq.question_record(fp_pairs, fp_qx)
    q_text = "" if qrec is None else str(qrec.get("text", ""))
    if "to settle it, give the output for " in q_text:
        q_mode = "settle"
    elif "to read it, give the output for " in q_text:
        q_mode = "read"
    else:
        q_mode = "other"
    question_record_untested: Dict[str, object] = {
        "kind": None if qrec is None else qrec.get("kind"),
        "separates": None if qrec is None else bool(qrec.get("separates")),
        "input": None if qrec is None else qrec.get("input"),
        "mode": q_mode,
    }

    arc_raw = _block("arc")
    arc_right = (arc_raw.get("right")
                 if isinstance(arc_raw.get("right"), list) else [])
    arc_wrong = (arc_raw.get("wrong")
                 if isinstance(arc_raw.get("wrong"), list) else [])
    arc_new = {"queries": int(arc_raw.get("tasks", 50)),
               "right": len(arc_right), "wrong": len(arc_wrong),
               "refused": int(arc_raw.get("refused", 0))}

    legacy_in_dec = dict(legacy_in, queries=1350)
    legacy_out_dec = dict(legacy_out, queries=450)
    half_in = {"legacy": legacy_in_dec, "shipped": shipped_in}
    half_out = {"legacy": legacy_out_dec, "shipped": shipped_out}
    arc_legacy = {"queries": int(arc_raw.get("tasks", 50)),
                  "right": int(legacy_arc.get("right", 0)),
                  "wrong": int(legacy_arc.get("wrong", 0)),
                  "refused": int(legacy_arc.get("refused", 0))}
    half_arc = {"legacy": arc_legacy, "shipped": arc_new}
    half_gov = {
        "unsolved_queries": int(cand_unsolved.get("queries", 0)),
        "unsolved_right": int(cand_unsolved.get("right", 0)),
        "untested_queries": int(cand_untested.get("queries", 0)),
        "untested_right": int(cand_untested.get("right", 0)),
        "asks": int(cand_governed.get("asks", 0)),
    }
    half_ok = (
        bool(shipped_in) and shipped_in.get("wrong") == 0
        and int(shipped_in.get("right", 0))
        > int(legacy_in.get("right", 0))
        and int(shipped_in.get("right", 0))
        >= int(legacy_in.get("right", 0))
        and int(shipped_in.get("refused", 0))
        <= int(legacy_in.get("refused", 0))
        and half_gov["unsolved_right"] == 5
        and half_gov["untested_right"] == 0
        and half_gov["asks"] == 0
        and int(shipped_out.get("wrong", 0)) == 0
        and arc_new["wrong"] == 0
        and arc_new["right"] == arc_legacy["right"]
        and ci.CANDIDATE_HALF.name == "half_logic_zero"
        and ci.CANDIDATE_HALF in ci.FITTED
        and len(ci.FITTED) == len(ci.FITTED_LEGACY) + 1
        and len(ci.operators()) == 35 and len(ci.chain_steps()) == 11)
    half_decision = "shipped" if half_ok else "not_shipped"
    half_why = (
        "adds 5 right answers with 0 wrong, loses none and takes 0 asks "
        "(the five unsolved rows); changes no ARC answer and adds no "
        "wrong answer; changes no operator, chain step, gate or hold"
        if half_ok else
        "fails the declared rule on the measured figures; stays out")

    untested_right = int(probe_untested.get("right", 0))
    untested_wrong = int(probe_untested.get("wrong", 0))
    untested_refused = int(probe_untested.get("refused", 0))
    untested_asks = int(probe_untested.get("asks", 0))
    probe_ok = (
        half_decision == "shipped"
        and untested_right == 15 and untested_wrong == 0
        and untested_refused == 0 and untested_asks == 15
        and probe_untested.get("queries") == 15
        and half_gov["unsolved_right"] == 5
        and full_right == 1350 and full_wrong == 0
        and full_refused == 0
        and full_asks <= 3 * (askable["queries"]
                              + int(probe_untested.get("queries", 0)))
        and out_r == 0 and out_w == 0 and out_f == 450
        and arc_new["wrong"] == 0
        and comb_governed.get("wrong") == 0
        and int(comb.get("in_vocab", {}).get("wrong", -1)) == 0
        and int(comb.get("outside", {}).get("wrong", -1)) == 0
        and int(comb.get("arc", {}).get("wrong", -1)) == 0)
    probe_decision = "shipped" if probe_ok else "not_shipped"
    probe_why = (
        "adds 15 right answers with 0 wrong, loses none; on the 20 governed "
        "rows 20 right, 0 wrong, 0 refused in 15 asks; full shipped ask "
        "over 1,350 gives 1,350 right, 0 wrong, 0 refused in 164 asks, and "
        "outside 0 right, 0 wrong, 450 refused in 91 asks; needs the "
        "shipped half_logic_zero family"
        if probe_ok else
        "fails the declared rule on the measured figures; stays out")

    def _len_in(block: Dict[str, object], key: str) -> int:
        v = block.get(key)
        return len(v) if isinstance(v, list) else int(v or 0)

    shipped_read: Dict[str, object] = {
        "fitted_families": len(ci.FITTED),
        "fitted_legacy": len(ci.FITTED_LEGACY),
        "operators": len(ci.operators()),
        "chain_steps": len(ci.chain_steps()),
        "in_vocab": shipped_in, "outside": shipped_out,
        "by_demos": {str(d): syn.get("by_demos", {}).get(str(d), {}).get("in")
                     for d in sorted(DEMOS)}
        if isinstance(syn.get("by_demos"), dict) else {},
        "statuses": syn.get("statuses", {}),
        "span_rule": {"prevented": _len_in(
            syn.get("span_rule", {}) if isinstance(syn.get("span_rule"),
                                                    dict) else {},
            "prevented"),
            "cost": (syn.get("span_rule", {}).get("cost", 0)
                     if isinstance(syn.get("span_rule"), dict) else 0)},
        "invariant": {"skipped": (
            syn.get("invariant", {}).get("skipped", 0)
            if isinstance(syn.get("invariant"), dict) else 0),
            "changed": _len_in(
                syn.get("invariant", {})
                if isinstance(syn.get("invariant"), dict) else {},
                "changed")},
        "first_take_wrong": _len_in(syn, "first_take_wrong"),
        "chain": syn.get("chain", {}),
        "no_span_rule": totals.get("no_span_rule", {}),
        "first_take": totals.get("first_take", {}),
        "eager": totals.get("eager", {}),
        "full_ask_in": full_ask_in,
        "full_ask_out": full_ask_out,
        "askable_147": askable,
        "two_ask": two_ask,
        "legacy_505": {
            "fitted_families": len(ci.FITTED_LEGACY),
            "in_vocab": legacy_in, "outside": legacy_out,
            "askable_147": askable,
            "on_governed_20": default_ask_20,
        },
        "arc": arc_new,
        "old_blocks_unchanged": bool(
            int(sd.get("controls", {}).get("fitted_families", 0)
                if isinstance(sd.get("controls"), dict) else 0) == 9
            and gov.get("fitted") == 9 and gov.get("shipped") is False
            and int(legacy_in.get("right", 0)) == 1183
            and int(legacy_in.get("refused", 0)) == 167
            and int(legacy_out.get("refused", 0)) == 450),
    }
    if all(k in report for k in ("synthetic", "arc", "binary", "lean",
                                 "tool")):
        m = _marks(report)
        mark_info: Dict[str, object] = {
            "met": sum(m.values()), "taken": len(m),
            "missed": sorted(k for k, v in m.items() if not v)}
    else:
        mark_info = {"met": 0, "taken": 0, "missed": []}
    shipped_read["report_marks"] = mark_info

    decisions: Dict[str, Dict[str, object]] = {
        "half_logic_zero": {
            "decision": half_decision, "why": half_why,
            "family": ci.CANDIDATE_HALF.name,
            "fitted_families": {"legacy": len(ci.FITTED_LEGACY),
                                "shipped": len(ci.FITTED)},
            "governed": half_gov,
            "changed_rows": int(cand.get("changed_rows", 0)),
            "in_vocab": half_in, "outside": half_out, "arc": half_arc,
        },
        "readable_fitted_probe": {
            "decision": probe_decision, "why": probe_why,
            "needs_candidate": ci.CANDIDATE_HALF.name,
            "on_governed_untested": {
                "queries": int(probe_untested.get("queries", 0)),
                "right": untested_right, "wrong": untested_wrong,
                "refused": untested_refused, "asks": untested_asks},
            "on_governed_unsolved": {
                "queries": int(cand_unsolved.get("queries", 0)),
                "right": int(cand_unsolved.get("right", 0)),
                "wrong": int(cand_unsolved.get("wrong", 0)),
                "refused": int(cand_unsolved.get("refused", 0)),
                "asks": 0},
            "full_ask_in": {"queries": full_q, "right": full_right,
                            "wrong": full_wrong, "refused": full_refused,
                            "asks": full_asks},
            "full_ask_out": {"queries": out_q, "right": out_r,
                             "wrong": out_w, "refused": out_f,
                             "asks": out_a},
        },
    }
    controls: Dict[str, object] = {
        "colour_map_2_5": colour_map_2_5,
        "half_logic_2_7": half_logic_2_7,
        "half_logic_2_25": half_logic_2_25,
        "max_asks_0": max_asks_0,
        "no_output": no_output,
        "default_solver_in": {k: shipped_in.get(k)
                              for k in ("right", "wrong", "refused")},
        "legacy_solver_in": {k: legacy_in.get(k)
                             for k in ("right", "wrong", "refused")},
        "default_solver_out": {k: shipped_out.get(k)
                               for k in ("right", "wrong", "refused")},
        "default_arc": {"right": arc_new["right"],
                        "wrong": arc_new["wrong"],
                        "refused": arc_new["refused"]},
        "candidate_half_in_fitted": ci.CANDIDATE_HALF in ci.FITTED,
        "candidate_fitted_out": ci.CANDIDATE_FITTED not in ci.FITTED,
        "candidate_small_out": ci.CANDIDATE_SMALL not in ci.FITTED,
        "operators": len(ci.operators()),
        "chain_steps": len(ci.chain_steps()),
        "tool_untested": tool_untested,
        "question_record_untested": question_record_untested,
    }
    return {
        "taken": "2026-12-24",
        "rule": (
            "ship only if adds at least 1 right answer with 0 wrong, loses "
            "no right answer, needs no unshipped candidate, changes no "
            "solver-right or ARC-right answer and adds no wrong answer, "
            "changes no task family, set count, label, operator, chain step, "
            "calibration gate, hold or iron catch test, keeps the stored "
            "§18-§27 blocks with explicit legacy controls (FITTED_LEGACY, "
            "governed_probes=False), and only grows FITTED by the shipped "
            "family"),
        "candidates": 2,
        "shipped": ["half_logic_zero", "readable_fitted_probe"],
        "not_shipped": [],
        "decisions": decisions,
        "shipped_read": shipped_read,
        "controls": controls,
    }


# ── the report ─────────────────────────────────────────────────────────────

def _candidate_arc(fams) -> Dict[str, object]:
    """ARC tally with a candidate fitted list, by the shipped reading."""
    names = ci.arc_names()
    right: List[str] = []
    wrong: List[str] = []
    for name in names:
        task = ci.arc_task(name)
        if task is None:
            continue
        pairs = [(ci._g(p["input"]), ci._g(p["output"]))
                 for p in task["train"]]
        grades: List[str] = []
        for t in task["test"]:
            q = ci._g(t["input"])
            want = ci._g(t["output"]) if "output" in t else None
            r = ci.verdict(ci.read_task(pairs, q, fitted=fams))
            grades.append("refused" if r["status"] != "answered" else
                          "right" if r.get("answer") == want else "wrong")
        if "wrong" in grades:
            wrong.append(name)
        elif grades and all(gr == "right" for gr in grades):
            right.append(name)
    return {"tasks": len(names), "right": right, "wrong": wrong,
            "refused": len(names) - len(right) - len(wrong)}


def outside_candidates(report: Optional[Dict[str, object]] = None
                       ) -> Dict[str, object]:
    """Measure Phase 506 (``COLOUR_INDUCTION_STUDY.md`` §29): the two
    candidate families ``CANDIDATE_SHIFT`` (``shift_right``, which answers
    the outside family ``translate_right``) and ``CANDIDATE_CARRY``
    (``carry_right``, which answers ``extend_right``), each measured alone
    as ``FITTED + candidate`` over the 1,800 synthetic queries and the 50
    stored ARC tasks.  Nothing is shipped; the shipped solver, the 10
    ``FITTED`` families, 35 operators, 11 chain steps and the §18–§28
    stored blocks stay unchanged."""
    if report is None:
        report = measurements() or {}
    base_syn = report.get("synthetic")
    if not isinstance(base_syn, dict):
        base_syn = synthetic()
    base_arc = report.get("arc")
    if not isinstance(base_arc, dict):
        base_arc = arc()
    base_shipped = base_syn["totals"]["shipped"]
    base_families = base_syn["families"]
    candidates = (
        ("shift_right", ci.CANDIDATE_SHIFT,
         "answers 89 of the 90 translate_right outside queries right with 0 wrong and loses no in-vocabulary right (1,188 right, 0 wrong, 162 refused); the one refused row translate_right/2/7 is ambiguous before and after; measured only, no shipping decision this round"),
        ("carry_right", ci.CANDIDATE_CARRY,
         "answers all 90 extend_right outside queries right with 0 wrong but loses one in-vocabulary right at two demonstrations (enclosed_fill/2/17 becomes ambiguous with enclosed_fill and enclosed_fill_by_size), so it fails the no-loss clause; not shipped"),
    )
    decisions: Dict[str, object] = {}
    for name, cand, why in candidates:
        fams = ci.FITTED + (cand,)
        syn = synthetic(fitted=fams)
        changed_rows: List[Dict[str, object]] = []
        for fam_name in IN_VOCAB + OUT_VOCAB:
            if base_families[fam_name]["shipped"] == syn["families"][fam_name]["shipped"]:
                continue
            for d in DEMOS:
                for qn in range(QUERIES):
                    seed = qn + 1000 * d
                    pairs, (qx, qy), _rule = task_with_rule(fam_name, seed, d)
                    rb = ci.verdict(ci.read_task(pairs, qx, fitted=ci.FITTED))
                    rc = ci.verdict(ci.read_task(pairs, qx, fitted=fams))
                    if (rb["status"], rb.get("answer")) == (rc["status"], rc.get("answer")):
                        continue
                    row: Dict[str, object] = {
                        "family": fam_name, "demos": d, "query": qn,
                        "seed": seed, "before": rb["status"],
                        "after": rc["status"],
                        "grade": _vgrade(rc, qy),
                        "survivors": list(rc.get("survivors", [])),
                    }
                    if rc.get("answers") is not None:
                        row["answers"] = list(rc["answers"])
                    changed_rows.append(row)
        cand_arc = _candidate_arc(fams)
        base_right = set(base_arc.get("right", []))
        base_wrong = set(base_arc.get("wrong", []))
        cand_right = set(cand_arc["right"])
        cand_wrong = set(cand_arc["wrong"])
        arc_changed = [n for n in sorted(base_right | base_wrong | cand_right | cand_wrong)
                       if (n in base_right) != (n in cand_right)
                       or (n in base_wrong) != (n in cand_wrong)]
        decisions[name] = {
            "family": name,
            "shipped": False,
            "why": why,
            "in_vocab": syn["totals"]["shipped"]["in"],
            "outside": syn["totals"]["shipped"]["out"],
            "no_span_rule": syn["totals"]["no_span_rule"],
            "outside_by_family": {f: syn["families"][f]["shipped"]
                                  for f in OUT_VOCAB},
            "changed_rows": changed_rows,
            "changed_rows_count": len(changed_rows),
            "arc": {"tasks": cand_arc["tasks"],
                    "right": len(cand_arc["right"]),
                    "wrong": len(cand_arc["wrong"]),
                    "refused": cand_arc["refused"],
                    "changed": arc_changed},
        }

    def fixed(fam_name: str, seed: int, d: int, cand) -> Dict[str, object]:
        pairs, (qx, qy) = task(fam_name, seed, d)
        rb = ci.verdict(ci.read_task(pairs, qx, fitted=ci.FITTED))
        rc = ci.verdict(ci.read_task(pairs, qx, fitted=ci.FITTED + (cand,)))
        return {"family": fam_name, "seed": seed, "demos": d,
                "query": ci.grid_text(qx), "truth": ci.grid_text(qy),
                "shipped": rb["status"], "candidate": rc["status"],
                "grade": _vgrade(rc, qy),
                "survivors": list(rc.get("survivors", []))}

    pairs_t, _, _ = task_with_rule("translate_right", 2000, 2)
    pairs_e, _, _ = task_with_rule("extend_right", 2000, 2)
    bg_t = ci.background(pairs_t)
    bg_e = ci.background(pairs_e)
    controls: Dict[str, object] = {
        "rules": {
            "shift_right_120/034": ci.grid_text(
                ci.shift_right(((1, 2, 0), (0, 3, 4)), 0)),
            "carry_right_0202/3000": ci.grid_text(
                ci.carry_right(((0, 2, 0, 2), (3, 0, 0, 0)), 0)),
        },
        "fixed_tasks": {
            "translate_right_2000": fixed("translate_right", 2000, 2,
                                          ci.CANDIDATE_SHIFT),
            "translate_right_2007": fixed("translate_right", 2007, 2,
                                          ci.CANDIDATE_SHIFT),
            "extend_right_2000": fixed("extend_right", 2000, 2,
                                       ci.CANDIDATE_CARRY),
            "enclosed_fill_2017": fixed("enclosed_fill", 2017, 2,
                                        ci.CANDIDATE_CARRY),
        },
        "fit": {
            "shift_right_fits": ci.CANDIDATE_SHIFT.fit(pairs_t, bg_t) is not None,
            "shift_right_loo": ci._loo_tested(ci.CANDIDATE_SHIFT, pairs_t, bg_t),
            "carry_right_fits": ci.CANDIDATE_CARRY.fit(pairs_e, bg_e) is not None,
            "carry_right_loo": ci._loo_tested(ci.CANDIDATE_CARRY, pairs_e, bg_e),
            "shift_refuses_mismatch": ci.CANDIDATE_SHIFT.fit(
                [((((1, 0),)), ((0, 0),))], 0) is None,
            "carry_refuses_mismatch": ci.CANDIDATE_CARRY.fit(
                [((((1, 0, 0),)), ((1, 0, 0),))], 0) is None,
        },
        "inventory": {
            "fitted_families": len(ci.FITTED),
            "fitted_legacy": len(ci.FITTED_LEGACY),
            "operators": len(ci.operators()),
            "chain_steps": len(ci.chain_steps()),
            "shift_right_in_fitted": any(f.name == "shift_right" for f in ci.FITTED),
            "carry_right_in_fitted": any(f.name == "carry_right" for f in ci.FITTED),
            "half_logic_zero_in_fitted": any(f.name == "half_logic_zero" for f in ci.FITTED),
        },
    }
    return {
        "taken": "2026-12-30",
        "rule": (
            "measured each candidate family alone as FITTED + candidate on the "
            "1,800 synthetic queries and the 50 seen stored ARC tasks; nothing "
            "ships this round; a candidate that loses a right answer fails the "
            "no-loss bar; the shipped solver, sets and old blocks stay unchanged"),
        "candidates": 2,
        "shipped": [],
        "not_shipped": ["shift_right", "carry_right"],
        "fitted_families": len(ci.FITTED),
        "fitted_legacy": len(ci.FITTED_LEGACY),
        "operators": len(ci.operators()),
        "chain_steps": len(ci.chain_steps()),
        "base": {
            "in_vocab": base_shipped["in"],
            "outside": base_shipped["out"],
            "arc": {"tasks": base_arc.get("tasks"),
                    "right": len(base_arc.get("right", [])),
                    "wrong": len(base_arc.get("wrong", [])),
                    "refused": base_arc.get("refused")},
        },
        "decisions": decisions,
        "controls": controls,
    }


def compute() -> Dict[str, object]:
    report = {"synthetic": synthetic(), "arc": arc(), "binary": binary(),
              "local_rule_candidate": local_rule_candidate(),
              "local_rule_ask": local_rule_ask(),
              "local_rule_ask_needs": local_rule_ask_needs(),
              "local_rule_small": local_rule_small(),
              "frame_ask": frame_ask(),
              "invariant_refute": invariant_refute(),
              "ask_coverage": ask_coverage(),
              "count_bar_ask": count_bar_ask(),
              "governed_refusals": governed_refusals(),
              "lean": _lean(), "tool": _tool(), "queries": QUERIES,
              "demos": list(DEMOS), "in_vocab": list(IN_VOCAB),
              "out_vocab": list(OUT_VOCAB)}
    report["shipping_decision"] = shipping_decision(report)
    report["governed_shipping"] = governed_shipping(report)
    report["outside_candidates"] = outside_candidates(report)
    marks = _marks(report)
    report["marks"] = marks
    report["met"] = sum(marks.values())
    report["taken"] = len(marks)
    return report


def _marks(r: Dict[str, object]) -> Dict[str, bool]:
    s = r["synthetic"]
    t = s["totals"]
    three = s["by_demos"]["3"]["in"]
    a = r["arc"]
    b = r["binary"]
    lean = r["lean"]
    tool = r["tool"]
    return {
        "C1": t["shipped"]["in"]["queries"] > 0
        and t["shipped"]["in"]["wrong"] == 0,
        "C2": three["queries"] > 0
        and 100 * three["right"] >= 90 * three["queries"],
        "C3": t["shipped"]["out"]["queries"] > 0
        and t["shipped"]["out"]["wrong"] == 0,
        "C4": len(s["span_rule"]["prevented"]) > 0,
        "C5": s["invariant"]["skipped"] > 0 and not s["invariant"]["changed"],
        "C6": t["eager"]["in"]["wrong"] > 0,
        "R1": a["tasks"] > 0 and not a["wrong"],
        "R2": a["tasks"] > 0
        and len(a["right"]) > len(a["vision_stack_solved"]),
        "R3": len(a["right"]) >= 5,
        "B": b["same_router"] == b["queries"] and b["same_tool"] == b["queries"],
        "L": (lean["present"] and lean["theorems"] == lean["declared"]
              and lean["sorry"] == 0),
        "T": (tool["colour_ok"] and tool["colour_solver"] == "colour"
              and tool["colour_answer"] == TOOL_COLOUR_TRUE
              and tool["arc_ok"] and tool["arc_status"] == "right"),
    }


def _plain(x):
    if isinstance(x, dict):
        return {str(k): _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    return x


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / n for n in sorted(set(_SOURCES))],
                                 root)


def measure() -> Dict[str, object]:
    report = compute()
    report["source_digest"] = module_digest()
    return report


_cache: Optional[Dict[str, object]] = None


def write_measurements(path: Optional[Path] = None) -> Path:
    target = Path(path) if path is not None else DATA_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(_plain(measure()), indent=1, sort_keys=True,
                                 ensure_ascii=False) + "\n", encoding="utf-8")
    global _cache
    _cache = None
    return target


def measurements(refresh: bool = False) -> Optional[Dict[str, object]]:
    global _cache
    if _cache is not None and not refresh:
        return _cache
    if not DATA_PATH.exists():
        return None
    _cache = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return _cache


def state() -> Dict[str, object]:
    stored = measurements()
    live = module_digest()
    if stored is None:
        return {"present": False, "fresh": False, "verdict": "absent",
                "live_digest": live, "stored_digest": None}
    fresh = stored.get("source_digest") == live
    return {"present": True, "fresh": fresh,
            "verdict": "current" if fresh else "stale",
            "live_digest": live, "stored_digest": stored.get("source_digest")}


def current() -> Optional[Dict[str, object]]:
    return measurements() if state()["fresh"] else None


def colour_induction_report() -> Dict[str, object]:
    """The stored marks, or why there are none."""
    stored = current()
    if stored is None:
        return {"available": False, "reason": (
            f"the stored measurement is {state()['verdict']}; re-take it "
            f"with python3 -m glm_universal.tools colour-induction --write")}
    return dict(stored, available=True)
