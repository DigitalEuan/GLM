"""``glm_universal.reasoning.colour_induction`` -- the gate of ``tool induce``
on colour grids whose shape may change, and ``tool arc`` on the stored ARC
tasks (Phase 178, part A).

*Created 22 October 2026.*

*Last altered 24 December 2026 (Phase 505: the zero-off half family ``CANDIDATE_HALF`` (``half_logic_zero``) ships as the tenth ``FITTED`` family of ``COLOUR_INDUCTION_STUDY.md`` §28 and the readable fitted probe ships as the ``untested`` path of ``ask_choice``, ``ask_text`` and ``ask_loop`` (``governed_probes=True`` default); ``FITTED_LEGACY`` keeps the nine pre-505 families and ``governed_probes=False`` keeps the Phase 503 ask for the stored blocks and controls).*

*Last altered 30 December 2026 (Phase 506: the candidate families ``CANDIDATE_SHIFT``
(``shift_right``) and ``CANDIDATE_CARRY`` (``carry_right``) of
``COLOUR_INDUCTION_STUDY.md`` §29 are added and measured, not shipped, so
``FITTED`` (10 families), ``operators()`` (35), ``chain_steps()`` (11) and all
stored blocks are unchanged).*

*Last altered 24 December 2026 (Phase 504: ``CANDIDATE_HALF`` (``half_logic_zero``)
and the readable fitted probe helpers ``governed_probe_pool``,
``governed_ask_choice`` and ``governed_ask_loop`` of
``COLOUR_INDUCTION_STUDY.md`` §27 are added; measured and not shipped, so
``FITTED``, the shipped ask and all stored blocks are unchanged).*

*Last altered 24 December 2026 (Phase 503: the count-probe ordering of
``COLOUR_INDUCTION_STUDY.md`` §25 ships as the default of ``ask_choice``,
``ask_text`` and ``ask_loop`` (``count_probes=True``); ``count_probes=False``
keeps the Phase 484 legacy choice for the stored blocks and controls.  No
other measured candidate ships; ``FITTED``, ``operators()`` and
``chain_steps()`` are unchanged).*

*Last altered 23 December 2026 (Phase 500: ``invariant_breaks`` and
``refute_by_invariant`` of ``COLOUR_INDUCTION_STUDY.md`` §23 -- the
demonstration invariants (shape, colour counts, no new colour) that a fully
read survivor's output on the query breaks; measured and not shipped, so
``read_task``, ``verdict`` and the shipped vocabulary are unchanged).*

*Last altered 23 December 2026 (Phase 499: the readable frame probe of
``COLOUR_INDUCTION_STUDY.md`` §22 -- ``frame_probe_pool`` builds small
frame grids the local-rule candidate ``local_rule_3x3`` can fully read,
``frame_ask_choice`` picks the first frame on which its reply differs from
another survivor's reply, and ``frame_ask_loop`` asks the oracle while the
verdict is ``ambiguous`` and the candidate is present; measured and not
shipped, so ``FITTED`` and the shipped ask machinery are unchanged).*

*Last altered 23 December 2026 (Phase 498: one candidate structured
local-rule class with few parameters defined as ``CANDIDATE_SMALL`` of
``COLOUR_INDUCTION_STUDY.md`` §21 -- the fitted family ``local_rule_small``
with 728 rules in four shapes (``copy``, ``shadow``, ``trigger``, ``count``)
over the eight neighbours; the family fits to the tuple of consistent rules
and a background cell where those rules disagree is unread; measured without
being added to ``FITTED``).*

*Last altered 23 December 2026 (Phase 496: the local-neighbourhood ask of
``COLOUR_INDUCTION_STUDY.md`` §19 -- ``local_rule_pool``,
``local_rule_ask_choice`` and ``local_rule_ask_loop`` build one 3x3 probe
grid per unread 3x3 neighbourhood key of the candidate family
``local_rule_3x3`` on the query, ask the oracle for the first probe not yet
asked, add a grid reply as a demonstration and read afresh, up to
``max_asks`` asks; ``_outcome_info`` and ``_outcome_fn`` take an optional
``fitted`` list; ``FITTED``, the shipped ask machinery and the candidate's
not-shipped status are unchanged).*

*Last altered 23 December 2026 (Phase 495: one fitted 3x3 local background
rule defined as the candidate family ``CANDIDATE_FITTED`` of
``COLOUR_INDUCTION_STUDY.md`` §18 and measured without being added to
``FITTED``; ``read_task`` accepts an optional ``fitted`` list, default the
shipped ``FITTED``).*

*Last altered 23 December 2026 (Phase 494: one exact line-drawing operator
added to the vocabulary of ``COLOUR_INDUCTION_STUDY.md`` §17 --
``lines_to_hub`` draws a straight line of a marker's colour from each
single-cell marker aligned with the one multi-cell object (the hub) to the
hub's edge, keeps the shape, returns ``None`` on a line that would cross
another object or when there is not exactly one hub, and carries
``composes=False`` so it is tried as a single operator only).*

*Last altered 23 December 2026 (Phase 493: one exact per-object operator
added to the vocabulary of ``COLOUR_INDUCTION_STUDY.md`` §16 --
``lift_objects`` moves each 4-connected object up by its own height, keeps
the shape, returns ``None`` when a move would leave the grid or overlap, and
carries ``composes=False`` so it is tried as a single operator only).*

*Last altered 23 December 2026 (Phase 492: the bounded chain ladder added to
the vocabulary of ``COLOUR_INDUCTION_STUDY.md`` §15 -- chains of three and
four steps over the 11 non-identity cell-permutation operators, tried only
when the lower tiers leave the task with no survivor, states merged by output
on every demonstration and the query, a declared bound of 64 states per step,
every extension counted).*

*Last altered 23 December 2026 (Phase 489: one exact operator added to the
vocabulary of ``COLOUR_INDUCTION_STUDY.md`` §12 -- ``bar_of_objects`` counts
4-connected non-background objects instead of cells, so the 10 wrong
``count_bar`` out-of-vocabulary answers become refusals).*

*Last altered 23 December 2026 (Phase 488: three exact families added to
the vocabulary of ``COLOUR_INDUCTION_STUDY.md`` §11 -- the parameter-free
operators ``tile_turn`` and ``swap_in_objects`` and the fitted family
``enclosed_fill_by_size``).*

*Last altered 23 December 2026 (Phase 486: the routing rule -- ``is_colour_task`` also counts a task whose grids do not all share one shape as a colour task, so a shape-mixed 0/1 task such as ``enclosed_fill`` seed 3008 reaches the colour solver; ``COLOUR_ROUTE_STUDY.md``).*

*Last altered 23 December 2026 (Phase 484: the two-grid fallback pool --
``fallback_pool`` is examined by ``ask_choice`` only when the declared pool
has no usable grid; ``ask_loop`` takes ``fallback=False`` for the unchanged
control; ``COLOUR_ASK_POOL_STUDY.md``).*

*Last altered 23 December 2026 (Phase 483: the corrected reading ask --
``ask_choice`` detects a candidate that triggers the unread parameter the
query needs and ranks by fully read survivors then labels hit; ``ask_loop``
records what each ask triggered and resolved; the reading sentence names the
missing parameter; ``COLOUR_ASK_READ_STUDY.md``).*

*Last altered 23 December 2026 (Phase 482: asking for the separating
example -- ``candidate_pool``, ``ask_choice``, ``ask_text`` and
``ask_loop``; ``tool induce`` names one further colour grid in an ambiguous
or unread refusal; ``COLOUR_ASK_STUDY.md``).*

*Last altered 23 December 2026 (Phase 481: three exact families added to the
vocabulary of ``COLOUR_INDUCTION_STUDY.md`` §10 -- the parameter-free
operators ``scale_by_distinct`` and ``bar_of_cells`` and the fitted family
``row_marker_colour``).*

*Reconstructed 31 October 2026 (repository check): the original was lost in
the October 2026 reorganisation; rebuilt from ``MASTER_PLAN.md`` (Phase
178), ``SYSTEM.md`` (the paragraph "Colour grids, objects and the frame
plane"), ``studies/GLM_ACADEMIC_PAPER.md`` §20.52, ``STATUS.md`` §2.1 item 9,
the row of ``tests/README.md`` for ``test_colour_induction.py``, the
interface of the Round 11 stand-in
(``source_material/.../rule30_round11/standins/colour_induction_standin.py``:
``parse_task``, ``is_colour_task``, ``induce_colour_text``, ``arc_text``),
``reasoning/pipeline_kit.py`` (the gate this module carries to colours) and
``reasoning/vision_stack.py`` (the size classes of the conditional
recolour).  The vocabulary below is the documented one; what the documents
do not fix (the exact operator list inside each documented group, the
object keys' encoding, the background rule's tie-break) is chosen here and
stated in the docstrings.  ``ColourInduction.lean`` is not in the tree at
this reconstruction; :data:`LEAN_THEOREMS` lists the five theorem names the
documents record (of twelve).*

Where it comes from
-------------------
``tool induce`` (:mod:`glm_universal.reasoning.pipeline_kit`, Phase 175)
induces a rule from demonstration pairs of 0/1 grids of one shape and
answers only when every fitting hypothesis agrees.  Its study left colours
and objects open; the frame-operator study (Phase 177) left two rules to
carry over: **read the invariant first** and **count evidence by span**.
This module is that widening, for grids of the colours ``0``-``9`` whose
shape may change from input to output.

The vocabulary
--------------
*Parameter-free operators* (:func:`operators`): the eight symmetries of the
square (``identity``, three turns, two mirrors, the two diagonals); gravity
towards each side; the crop to the box of the non-background cells; scaling
by 2 and 3 and by the number of distinct non-background colours
(``scale_by_distinct``); the single-colour bar of the non-background count
(``bar_of_cells``: one row of the one non-background colour, as long as the
count of non-background cells; ``bar_of_objects``: one row of the one
non-background colour, as long as the count of 4-connected non-background
objects); swapping the two colours inside an
connected two-colour object (``swap_in_objects``); lifting each 4-connected
object up by its own height (``lift_objects``); drawing a straight line of a
marker's colour to the one multi-cell hub (``lines_to_hub``); tiling ``1x2``, ``2x1``,
``2x2`` and the four quarter turns (``tile_turn``: rows
``g | rotate270(g)`` and ``rotate180(g) | rotate90(g)`` on a square grid);
mirrors (the grid beside its mirror image, above it, and the four-fold
kaleidoscope); the four halves; symmetry completion (a background cell takes
the colour of its mirror image left-right, up-down, or under both).
*Two-step compositions*: any two non-identity operators in turn, read in the
same tier as single operators (the union tier of ``pipeline_kit``).
*The bounded chain ladder* (:func:`chain_steps`, :func:`_chain_reading`):
chains of three to four steps over the 11 non-identity cell-permutation
operators (the seven non-identity symmetries and the four gravities), tried
only when the lower tiers leave the task with no survivor; the ladder
deepens one step at a time, merges partial chains with the same output on
every demonstration input and the query, counts every extension it tries,
and carries at most ``CHAIN_STEP_BOUND`` (64) distinct states after a step;
if a step raises the frontier above the bound the tier stops and discards its
readings (the task stays ``unsolved``).
*Fitted families* (:data:`FITTED`), each with a parameter read off the
demonstrations: a colour map (the output a function of the input cell by
cell, ``GLM.ColourInduction.fit_iff_functional``); object recolouring, a
connected object's new colour a function of its colour and its size class,
its size rank, or whether it touches the border; enclosed fill (background
cells not connected to the border through background take one colour), and
enclosed fill by the region's cell count (``enclosed_fill_by_size``: the
fill colour a function of the enclosed region's size, with a one-colour
default when all demonstrated fills agree); half logic (the two halves either
side of a divider, or the two equal halves, combined cell by cell by a fitted
truth table); and row marker colour (each row has one non-background marker
and becomes one solid colour, a function of the marker's column).

The three layers
----------------
1. **The invariant reading** (:func:`read_invariants`).  Each pair is read
   first for what it keeps: the colour counts, the colour set, the shape.  A
   cell permutation keeps the colour counts
   (``GLM.ColourInduction.count_perm``), so when a demonstration changes them
   no symmetry, gravity or composition of them is tried; no parameter-free
   operator brings in a colour, so when an output shows a colour its input
   lacks none is tried; when a demonstration changes shape no shape-keeping
   hypothesis is tried.  The hypotheses skipped are counted
   (figure ``skipped_by_invariant``); skipping changes no answer, since every
   skipped hypothesis fails a demonstration.
2. **The fit.**  Every hypothesis not skipped is run on every demonstration;
   the survivors are those that reproduce every output.  A fitted family's
   parameter is read off all the demonstrations.
3. **The gate** (:func:`verdict`).  The query is answered only when every
   survivor gives it the same output and at least one survivor is
   **tested**.  A parameter-free operator is tested by any demonstration it
   fits (it has nothing to fit); a fitted family is tested only when, fitted
   to all the demonstrations but one, it reproduces the one left out -- the
   **span rule** (``GLM.ColourInduction.untested_never_answers``), so one
   demonstration of a recolour is never answered.  A fitted survivor whose
   parameter the query needs but no demonstration showed (a colour the map
   never read, an object key never seen) forces a refusal -- the **unread
   rule** (``GLM.ColourInduction.unread_fitted_refuses``); the first take of
   Phase 178 set such survivors aside and answered from the rest, and was
   wrong ten times.  The gate is sound (``GLM.ColourInduction.gate_sound``):
   an answer is the true rule's whenever the true rule is in the vocabulary.

The background
--------------
One background per task (the second take's fix for a generator artefact):
the colour most frequent over every demonstration input and the query, the
smaller colour on a tie (:func:`background`).

Exactness
---------
Integers and tuples only (D7).
"""

from __future__ import annotations

import json
from collections import Counter
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from .vision_stack import size_bucket

__all__ = [
    "LEAN_FILE", "LEAN_THEOREMS", "Grid", "parse_grid", "grid_text",
    "parse_task", "is_colour_task", "background", "components",
    "operators", "CHAIN_MIN_STEPS", "CHAIN_MAX_STEPS", "CHAIN_STEP_BOUND",
    "chain_steps", "FITTED", "FITTED_LEGACY", "CANDIDATE_FITTED",
    "CANDIDATE_SMALL", "CANDIDATE_HALF", "CANDIDATE_SHIFT",
    "CANDIDATE_CARRY",
    "read_invariants", "invariant_breaks", "refute_by_invariant",
    "read_task", "verdict",
    "solve", "candidate_pool", "ask_choice", "ask_text", "ask_loop",
    "count_probe_pool", "count_ask_choice", "count_ask_loop",
    "governed_probe_pool", "governed_ask_choice", "governed_ask_loop",
    "local_rule_pool", "local_rule_ask_choice", "local_rule_ask_loop",
    "frame_probe_pool", "frame_ask_choice", "frame_ask_loop",
    "induce_colour_text", "induce_tool_text", "arc_names",
    "arc_task_path", "arc_task", "arc_solve", "arc_text", "USAGE",
]

LEAN_FILE = "RequestProject/GLM/ColourInduction.lean"
#: The theorem names the surviving documents record (``MASTER_PLAN.md``
#: Phase 178: twelve theorems, of which these five are named).
LEAN_THEOREMS: Tuple[str, ...] = (
    "count_perm", "fit_iff_functional", "gate_sound",
    "untested_never_answers", "unread_fitted_refuses")

Grid = Tuple[Tuple[int, ...], ...]
Pairs = Sequence[Tuple[Grid, Grid]]

#: The chain ladder (Phase 492, ``COLOUR_INDUCTION_STUDY.md`` §15): chains of
#: three or four costed steps, at most 64 distinct states kept after a step.
CHAIN_MIN_STEPS = 3
CHAIN_MAX_STEPS = 4
CHAIN_STEP_BOUND = 64

USAGE = ("give demonstrations and a query: 'IN -> OUT ; IN -> OUT ? QUERY', "
         "each grid as rows of colours 0-9 split by '/', e.g. tool induce "
         "120/300 -> 021/003 ; 450/060 -> 054/060 ? 708/090")


# ── grids ──────────────────────────────────────────────────────────────────

def parse_grid(text: str) -> Optional[Grid]:
    """Rows split by ``/``; a row is a run of digits (``0120``) or colours
    split by spaces or commas (``0 1 2 0``).  Colours ``0``-``9``; ``None``
    if the text is not a rectangular grid of them."""
    rows = [r.strip() for r in text.strip().split("/")]
    if not rows or any(not r for r in rows):
        return None
    out: List[Tuple[int, ...]] = []
    for r in rows:
        cells = r.replace(",", " ").split()
        if len(cells) == 1:
            cells = list(cells[0])
        if not cells or any(not c.isdigit() or len(c) != 1 for c in cells):
            return None
        out.append(tuple(int(c) for c in cells))
    if len({len(r) for r in out}) != 1:
        return None
    return tuple(out)


def grid_text(g: Optional[Grid]) -> str:
    if g is None:
        return "(none)"
    return "/".join("".join(str(v) for v in row) for row in g)


def _shape(g: Grid) -> Tuple[int, int]:
    return (len(g), len(g[0]) if g else 0)


def _colours(g: Grid) -> Counter:
    return Counter(v for row in g for v in row)


def parse_task(arg: str) -> Tuple[Optional[List[Tuple[Grid, Grid]]],
                                  Optional[Grid], str]:
    """``IN -> OUT ; IN -> OUT ? QUERY`` as ``(pairs, query, "")``, or
    ``(None, None, reason)``."""
    if "?" not in arg:
        return None, None, "no query"
    left, qtext = arg.rsplit("?", 1)
    pairs: List[Tuple[Grid, Grid]] = []
    for part in [p for p in left.split(";") if p.strip()]:
        if "->" not in part:
            return None, None, f"{part.strip()!r} is not 'IN -> OUT'"
        a, b = part.split("->", 1)
        x, y = parse_grid(a), parse_grid(b)
        if x is None or y is None:
            bad = a if x is None else b
            return None, None, f"{bad.strip()!r} is not a grid of colours 0-9"
        pairs.append((x, y))
    query = parse_grid(qtext)
    if query is None:
        return None, None, f"{qtext.strip()!r} is not a grid of colours 0-9"
    if not pairs:
        return None, None, "no demonstrations"
    return pairs, query, ""


def is_colour_task(pairs: Pairs, query: Grid) -> bool:
    """A colour task: some cell holds a colour other than 0 and 1, the
    grids do not all share one shape, or some demonstration changes shape.
    Every other task is a binary one-shape task and goes to
    :mod:`pipeline_kit` exactly as before.

    Phase 486 (``COLOUR_ROUTE_STUDY.md``): the shape clause reads all the
    grids of the task (demonstration inputs, demonstration outputs and the
    query), because the binary pipeline kit needs its demonstrations and
    query to share one shape.  A task whose grids differ in shape from one
    another, such as ``enclosed_fill`` seed 3008 (shapes 7x7, 5x7, 5x5 and
    6x7 in colours 0 and 1), is therefore a colour task."""
    grids = [g for p in pairs for g in p] + [query]
    if any(v not in (0, 1) for g in grids for row in g for v in row):
        return True
    if len({_shape(g) for g in grids}) > 1:
        return True
    return any(_shape(a) != _shape(b) for a, b in pairs)


def background(pairs: Pairs, query: Optional[Grid] = None) -> int:
    """One background per task: the colour most frequent over every
    demonstration input and the query (the smaller colour on a tie)."""
    total: Counter = Counter()
    for x, _ in pairs:
        total.update(_colours(x))
    if query is not None:
        total.update(_colours(query))
    if not total:
        return 0
    return min(total, key=lambda c: (-total[c], c))


# ── parameter-free operators ───────────────────────────────────────────────

def _rot90(g: Grid) -> Grid:
    h, w = _shape(g)
    return tuple(tuple(g[h - 1 - r][c] for r in range(h)) for c in range(w))


def _rot180(g: Grid) -> Grid:
    return tuple(tuple(reversed(row)) for row in reversed(g))


def _rot270(g: Grid) -> Grid:
    h, w = _shape(g)
    return tuple(tuple(g[r][w - 1 - c] for r in range(h)) for c in range(w))


def _flip_h(g: Grid) -> Grid:
    return tuple(tuple(reversed(row)) for row in g)


def _flip_v(g: Grid) -> Grid:
    return tuple(reversed(g))


def _transpose(g: Grid) -> Grid:
    return tuple(zip(*g))


def _antitranspose(g: Grid) -> Grid:
    return _rot180(_transpose(g))


def gravity(g: Grid, bg: int, side: str) -> Grid:
    """Every non-background cell slides towards ``side`` (``down``, ``up``,
    ``left``, ``right``), keeping its order."""
    if side in ("left", "right"):
        rows = []
        for row in g:
            cells = [v for v in row if v != bg]
            pad = [bg] * (len(row) - len(cells))
            rows.append(tuple(cells + pad if side == "left" else pad + cells))
        return tuple(rows)
    t = _transpose(g)
    return _transpose(gravity(t, bg, "left" if side == "up" else "right"))


def crop(g: Grid, bg: int) -> Optional[Grid]:
    """The box of the non-background cells; ``None`` if there are none."""
    cells = [(r, c) for r, row in enumerate(g) for c, v in enumerate(row)
             if v != bg]
    if not cells:
        return None
    r0, r1 = min(r for r, _ in cells), max(r for r, _ in cells)
    c0, c1 = min(c for _, c in cells), max(c for _, c in cells)
    return tuple(tuple(g[r][c0:c1 + 1]) for r in range(r0, r1 + 1))


def scale(g: Grid, k: int) -> Grid:
    return tuple(tuple(v for v in row for _ in range(k))
                 for row in g for _ in range(k))


def tile(g: Grid, down: int, across: int) -> Grid:
    return tuple(tuple(row) * across for _ in range(down) for row in g)


def scale_by_distinct(g: Grid, bg: int) -> Optional[Grid]:
    """Scale each cell by the number of distinct non-background colours;
    ``None`` when the grid has no non-background cell."""
    cols = {v for row in g for v in row if v != bg}
    if not cols:
        return None
    return scale(g, len(cols))


def bar_of_cells(g: Grid, bg: int) -> Optional[Grid]:
    """One row of the one non-background colour, as long as the count of
    non-background cells; ``None`` when there are none or more than one
    non-background colour."""
    cells = [v for row in g for v in row if v != bg]
    if not cells or len(set(cells)) != 1:
        return None
    return ((cells[0],) * len(cells),)


def bar_of_objects(g: Grid, bg: int) -> Optional[Grid]:
    """One row of the one non-background colour, as long as the count of
    4-connected non-background objects; ``None`` when there are none or more
    than one non-background colour."""
    cells = [v for row in g for v in row if v != bg]
    if not cells or len(set(cells)) != 1:
        return None
    return ((cells[0],) * len(components(g, bg)),)


def shift_right(g: Grid, bg: int) -> Grid:
    """Each row shifted one cell right; the first cell becomes ``bg``
    (the rule behind the candidate family ``CANDIDATE_SHIFT`` of Phase 506)."""
    return tuple((bg,) + tuple(r[:-1]) for r in g)


def carry_right(g: Grid, bg: int) -> Grid:
    """Each row carries its last non-background colour to the right; cells
    before the first non-background cell stay ``bg`` (the rule behind the
    candidate family ``CANDIDATE_CARRY`` of Phase 506)."""
    out: List[Tuple[int, ...]] = []
    for r in g:
        row: List[int] = []
        cur = bg
        for v in r:
            cur = v if v != bg else cur
            row.append(cur)
        out.append(tuple(row))
    return tuple(out)


def tile_turn(g: Grid, bg: int) -> Optional[Grid]:
    """On a square grid, the 2x2 tiling of its four quarter turns: rows
    ``g | rotate270(g)`` above ``rotate180(g) | rotate90(g)``; ``None`` on a
    non-square grid."""
    h, w = _shape(g)
    if h != w:
        return None
    a, b, c, d = g, _rot270(g), _rot180(g), _rot90(g)
    return tuple([a[i] + b[i] for i in range(h)]
                 + [c[i] + d[i] for i in range(h)])


def swap_in_objects(g: Grid, bg: int) -> Optional[Grid]:
    """Swap the two colours inside every 4-connected non-background object
    (objects joined through any non-background colour); ``None`` when any
    object holds fewer or more than two colours."""
    h, w = _shape(g)
    seen = [[False] * w for _ in range(h)]
    swaps: List[Tuple[int, int, List[Tuple[int, int]]]] = []
    for r in range(h):
        for c in range(w):
            if seen[r][c] or g[r][c] == bg:
                continue
            stack, cells = [(r, c)], []
            seen[r][c] = True
            while stack:
                a, b = stack.pop()
                cells.append((a, b))
                for aa, bb in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                    if 0 <= aa < h and 0 <= bb < w and not seen[aa][bb] \
                            and g[aa][bb] != bg:
                        seen[aa][bb] = True
                        stack.append((aa, bb))
            cols = sorted({g[a][b] for a, b in cells})
            if len(cols) != 2:
                return None
            swaps.append((cols[0], cols[1], cells))
    out = [list(row) for row in g]
    for a, b, cells in swaps:
        for r, c in cells:
            out[r][c] = b if g[r][c] == a else a
    return tuple(tuple(row) for row in out)


def lift_objects(g: Grid, bg: int) -> Optional[Grid]:
    """Move each 4-connected non-background object up by its own height: an
    object with top row r0 and bottom row r1 moves up h = r1 - r0 + 1 rows
    (Phase 493).  ``None`` when a moved cell leaves the grid or lands on a
    cell already taken by another object."""
    h, w = _shape(g)
    out = [[bg] * w for _ in range(h)]
    for col, cells in components(g, bg):
        r0 = min(r for r, c in cells)
        r1 = max(r for r, c in cells)
        shift = -(r1 - r0 + 1)
        for r, c in cells:
            nr = r + shift
            if nr < 0 or out[nr][c] != bg:
                return None
            out[nr][c] = col
    return tuple(tuple(row) for row in out)


def lines_to_hub(g: Grid, bg: int) -> Optional[Grid]:
    """Draw a straight line from each single-cell marker to the hub: the
    one 4-connected non-background object with more than one cell (Phase
    494).  A marker that shares a row of the hub's row span draws along its
    row to the hub's nearer column edge; a marker that shares a column of
    the hub's column span draws along its column to the hub's nearer row
    edge; a marker that shares neither is left alone.  ``None`` when there is
    not exactly one hub and every other object is a single cell, or when a
    line would write over a cell that is not background."""
    comps = components(g, bg)
    big = [(col, cells) for col, cells in comps if len(cells) > 1]
    if len(big) != 1:
        return None
    _hub_col, hub_cells = big[0]
    h0 = min(r for r, _ in hub_cells)
    h1 = max(r for r, _ in hub_cells)
    c0 = min(c for _, c in hub_cells)
    c1 = max(c for _, c in hub_cells)
    out = [list(row) for row in g]
    for col, cells in comps:
        if len(cells) > 1:
            continue
        r, c = cells[0]
        if h0 <= r <= h1:
            if c < c0:
                line = [(r, cc) for cc in range(c + 1, c0)]
            elif c > c1:
                line = [(r, cc) for cc in range(c1 + 1, c)]
            else:
                return None
        elif c0 <= c <= c1:
            if r < h0:
                line = [(rr, c) for rr in range(r + 1, h0)]
            elif r > h1:
                line = [(rr, c) for rr in range(h1 + 1, r)]
            else:
                return None
        else:
            continue
        for rr, cc in line:
            if out[rr][cc] != bg:
                return None
            out[rr][cc] = col
    return tuple(tuple(row) for row in out)


def _mirror_h(g: Grid) -> Grid:
    return tuple(tuple(row) + tuple(reversed(row)) for row in g)


def _mirror_v(g: Grid) -> Grid:
    return tuple(g) + tuple(reversed(g))


def half(g: Grid, which: str) -> Optional[Grid]:
    """A half: ``left``/``right`` takes the first/last ``w // 2`` columns
    (an odd middle column, a divider, is left out), ``top``/``bottom`` the
    same for rows; ``None`` on a grid of one column (row)."""
    h, w = _shape(g)
    if which in ("left", "right"):
        if w < 2:
            return None
        k = w // 2
        return tuple(tuple(row[:k] if which == "left" else row[w - k:])
                     for row in g)
    if h < 2:
        return None
    k = h // 2
    return tuple(g[:k]) if which == "top" else tuple(g[h - k:])


def complete(g: Grid, bg: int, axes: str) -> Grid:
    """Symmetry completion: a background cell takes the colour of its mirror
    image left-right (``h``), up-down (``v``), or the first non-background
    of its three images (``hv``)."""
    h, w = _shape(g)
    out = []
    for r in range(h):
        row = []
        for c in range(w):
            v = g[r][c]
            if v == bg:
                images = {"h": [(r, w - 1 - c)], "v": [(h - 1 - r, c)],
                          "hv": [(r, w - 1 - c), (h - 1 - r, c),
                                 (h - 1 - r, w - 1 - c)]}[axes]
                for rr, cc in images:
                    if g[rr][cc] != bg:
                        v = g[rr][cc]
                        break
            row.append(v)
        out.append(tuple(row))
    return tuple(out)


Op = Callable[[Grid, int], Optional[Grid]]


class Operator:
    """A parameter-free operator, with what it always keeps: the colour
    counts (``count_keep``: a cell permutation) and the shape
    (``shape_keep``).  ``composes`` says whether the operator is used as a
    step of a two-step chain; ``lift_objects`` is not (Phase 493)."""

    __slots__ = ("name", "run", "count_keep", "shape_keep", "composes")

    def __init__(self, name: str, run: Op, count_keep: bool,
                 shape_keep: bool, composes: bool = True):
        self.name = name
        self.run = run
        self.count_keep = count_keep
        self.shape_keep = shape_keep
        self.composes = composes


def _o(name: str, run: Op, count_keep: bool = False,
       shape_keep: bool = False, composes: bool = True) -> Operator:
    return Operator(name, run, count_keep, shape_keep, composes)


_OPERATORS: Tuple[Operator, ...] = (
    # the eight symmetries (cell permutations: they keep the colour counts)
    _o("identity", lambda g, bg: g, True, True),
    _o("rotate90", lambda g, bg: _rot90(g), True),
    _o("rotate180", lambda g, bg: _rot180(g), True, True),
    _o("rotate270", lambda g, bg: _rot270(g), True),
    _o("flip_h", lambda g, bg: _flip_h(g), True, True),
    _o("flip_v", lambda g, bg: _flip_v(g), True, True),
    _o("transpose", lambda g, bg: _transpose(g), True),
    _o("antitranspose", lambda g, bg: _antitranspose(g), True),
    # gravity (cell permutations too)
    _o("gravity_down", lambda g, bg: gravity(g, bg, "down"), True, True),
    _o("gravity_up", lambda g, bg: gravity(g, bg, "up"), True, True),
    _o("gravity_left", lambda g, bg: gravity(g, bg, "left"), True, True),
    _o("gravity_right", lambda g, bg: gravity(g, bg, "right"), True, True),
    # crop
    _o("crop", crop),
    # scaling
    _o("scale2", lambda g, bg: scale(g, 2)),
    _o("scale3", lambda g, bg: scale(g, 3)),
    _o("scale_by_distinct", scale_by_distinct),
    # counting bars
    _o("bar_of_cells", bar_of_cells),
    _o("bar_of_objects", bar_of_objects),
    # swapping colours inside objects
    _o("swap_in_objects", swap_in_objects, False, True),
    # per-object lift (single operator only, not a two-step chain step)
    _o("lift_objects", lift_objects, False, True, composes=False),
    # line drawing to the hub (single operator only, not a two-step chain step)
    _o("lines_to_hub", lines_to_hub, False, True, composes=False),
    # tiling
    _o("tile1x2", lambda g, bg: tile(g, 1, 2)),
    _o("tile2x1", lambda g, bg: tile(g, 2, 1)),
    _o("tile2x2", lambda g, bg: tile(g, 2, 2)),
    _o("tile_turn", tile_turn),
    # mirrors
    _o("mirror_h", lambda g, bg: _mirror_h(g)),
    _o("mirror_v", lambda g, bg: _mirror_v(g)),
    _o("mirror_4", lambda g, bg: _mirror_v(_mirror_h(g))),
    # halves
    _o("half_left", lambda g, bg: half(g, "left")),
    _o("half_right", lambda g, bg: half(g, "right")),
    _o("half_top", lambda g, bg: half(g, "top")),
    _o("half_bottom", lambda g, bg: half(g, "bottom")),
    # symmetry completion
    _o("complete_h", lambda g, bg: complete(g, bg, "h"), False, True),
    _o("complete_v", lambda g, bg: complete(g, bg, "v"), False, True),
    _o("complete_hv", lambda g, bg: complete(g, bg, "hv"), False, True),
)


def operators() -> Tuple[Operator, ...]:
    """The parameter-free operators of the vocabulary, in reading order."""
    return _OPERATORS


def chain_steps() -> Tuple[Operator, ...]:
    """The 11 costed steps of the chain ladder: the non-identity
    cell-permutation operators (seven symmetries and four gravities)."""
    return tuple(o for o in _OPERATORS
                 if o.name != "identity" and o.count_keep)


# ── objects ────────────────────────────────────────────────────────────────

def components(g: Grid, bg: int) -> List[Tuple[int, Tuple[Tuple[int, int], ...]]]:
    """The objects: maximal 4-connected sets of cells of one non-background
    colour, as ``(colour, cells)`` in reading order of their first cell."""
    h, w = _shape(g)
    seen = [[False] * w for _ in range(h)]
    out = []
    for r in range(h):
        for c in range(w):
            if seen[r][c] or g[r][c] == bg:
                continue
            colour = g[r][c]
            stack, cells = [(r, c)], []
            seen[r][c] = True
            while stack:
                a, b = stack.pop()
                cells.append((a, b))
                for aa, bb in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                    if 0 <= aa < h and 0 <= bb < w and not seen[aa][bb] \
                            and g[aa][bb] == colour:
                        seen[aa][bb] = True
                        stack.append((aa, bb))
            out.append((colour, tuple(sorted(cells))))
    return out


def _object_keys(kind: str, g: Grid, comps) -> List[Tuple[int, object]]:
    """Each object's key for one recolouring family: its colour with its size
    class (the vision stack's classes, :func:`vision_stack.size_bucket`), its
    dense size rank in the grid (0 the largest), or whether it touches the
    border."""
    h, w = _shape(g)
    if kind == "size":
        return [(col, size_bucket(len(cells))) for col, cells in comps]
    if kind == "rank":
        sizes = sorted({len(cells) for _, cells in comps}, reverse=True)
        return [(col, sizes.index(len(cells))) for col, cells in comps]
    if kind == "border":
        return [(col, any(r in (0, h - 1) or c in (0, w - 1)
                          for r, c in cells)) for col, cells in comps]
    raise KeyError(kind)


def _enclosed(g: Grid, bg: int) -> List[Tuple[int, int]]:
    """Background cells not 4-connected to the border through background."""
    h, w = _shape(g)
    seen = [[False] * w for _ in range(h)]
    stack = [(r, c) for r in range(h) for c in range(w)
             if (r in (0, h - 1) or c in (0, w - 1)) and g[r][c] == bg]
    for r, c in stack:
        seen[r][c] = True
    while stack:
        r, c = stack.pop()
        for rr, cc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= rr < h and 0 <= cc < w and not seen[rr][cc] \
                    and g[rr][cc] == bg:
                seen[rr][cc] = True
                stack.append((rr, cc))
    return [(r, c) for r in range(h) for c in range(w)
            if g[r][c] == bg and not seen[r][c]]


def _split(g: Grid, bg: int, orient: str) -> Optional[Tuple[Grid, Grid]]:
    """The two halves for half logic: either side of a divider (a middle
    column, or row for ``orient="tb"``, of one non-background colour) or the
    two equal halves of an even grid."""
    if orient == "tb":
        s = _split(_transpose(g), bg, "lr")
        return None if s is None else (_transpose(s[0]), _transpose(s[1]))
    h, w = _shape(g)
    if w % 2 == 1:
        d = w // 2
        col = {g[r][d] for r in range(h)}
        if w < 3 or len(col) != 1 or bg in col:
            return None
        return (tuple(tuple(row[:d]) for row in g),
                tuple(tuple(row[d + 1:]) for row in g))
    if w < 2:
        return None
    k = w // 2
    return (tuple(tuple(row[:k]) for row in g),
            tuple(tuple(row[k:]) for row in g))


# ── fitted families ────────────────────────────────────────────────────────
#
# A family is (fit, apply): ``fit(pairs, bg)`` reads the parameter off every
# demonstration, or ``None`` when no parameter reproduces them all;
# ``apply(param, grid, bg)`` is ``(output, unread)`` -- ``unread`` lists what
# the grid needs that the parameter never read (then the output is ``None``).

def _fit_colour_map(pairs: Pairs, bg: int):
    m: Dict[int, int] = {}
    for x, y in pairs:
        if _shape(x) != _shape(y):
            return None
        for rx, ry in zip(x, y):
            for a, b in zip(rx, ry):
                if m.setdefault(a, b) != b:
                    return None
    return m


def _apply_colour_map(m, g: Grid, bg: int):
    missing = sorted({v for row in g for v in row} - set(m))
    if missing:
        return None, [f"colour {c}" for c in missing]
    return tuple(tuple(m[v] for v in row) for row in g), []


def _fit_recolour(kind: str):
    def fit(pairs: Pairs, bg: int):
        m: Dict[Tuple[int, object], int] = {}
        for x, y in pairs:
            if _shape(x) != _shape(y):
                return None
            for rx, ry in zip(x, y):
                for a, b in zip(rx, ry):
                    if a == bg and b != bg:
                        return None
            comps = components(x, bg)
            for (col, cells), key in zip(comps, _object_keys(kind, x, comps)):
                outs = {y[r][c] for r, c in cells}
                if len(outs) != 1:
                    return None
                o = outs.pop()
                if m.setdefault(key, o) != o:
                    return None
        return m
    return fit


def _apply_recolour(kind: str):
    def apply(m, g: Grid, bg: int):
        comps = components(g, bg)
        keys = _object_keys(kind, g, comps)
        missing = sorted({k for k in keys if k not in m}, key=repr)
        if missing:
            return None, [f"object key {k}" for k in missing]
        out = [list(row) for row in g]
        for (_col, cells), key in zip(comps, keys):
            for r, c in cells:
                out[r][c] = m[key]
        return tuple(tuple(row) for row in out), []
    return apply


def _fit_fill(pairs: Pairs, bg: int):
    colour: Optional[int] = None
    for x, y in pairs:
        if _shape(x) != _shape(y):
            return None
        inside = set(_enclosed(x, bg))
        for r, (rx, ry) in enumerate(zip(x, y)):
            for c, (a, b) in enumerate(zip(rx, ry)):
                if (r, c) in inside:
                    if colour is None:
                        colour = b
                    if b != colour:
                        return None
                elif a != b:
                    return None
    return ("fill", colour)


def _apply_fill(param, g: Grid, bg: int):
    colour = param[1]
    inside = _enclosed(g, bg)
    if inside and colour is None:
        return None, ["the fill colour"]
    out = [list(row) for row in g]
    for r, c in inside:
        out[r][c] = colour
    return tuple(tuple(row) for row in out), []


def _fit_halves(orient: str):
    def fit(pairs: Pairs, bg: int):
        table: Dict[Tuple[bool, bool], int] = {}
        for x, y in pairs:
            s = _split(x, bg, orient)
            if s is None:
                return None
            a, b = s
            if _shape(a) != _shape(y) or _shape(b) != _shape(y):
                return None
            for ra, rb, ry in zip(a, b, y):
                for va, vb, vy in zip(ra, rb, ry):
                    key = (va != bg, vb != bg)
                    if table.setdefault(key, vy) != vy:
                        return None
        return table
    return fit


def _apply_halves(orient: str):
    def apply(table, g: Grid, bg: int):
        s = _split(g, bg, orient)
        if s is None:
            return None, ["a divider or two equal halves"]
        a, b = s
        keys = {(va != bg, vb != bg) for ra, rb in zip(a, b)
                for va, vb in zip(ra, rb)}
        missing = sorted(k for k in keys if k not in table)
        if missing:
            return None, [f"half cells {k}" for k in missing]
        return tuple(tuple(table[(va != bg, vb != bg)]
                           for va, vb in zip(ra, rb))
                     for ra, rb in zip(a, b)), []
    return apply


def _split_zero(g: Grid) -> Optional[Tuple[Grid, Grid]]:
    """The two halves for the Phase 504 candidate ``half_logic_zero``: an
    odd width of at least 3 with a middle column of one colour (any colour,
    including the background), giving two non-empty equal-width halves."""
    h, w = _shape(g)
    if w < 3 or w % 2 == 0:
        return None
    d = w // 2
    col = {g[r][d] for r in range(h)}
    if len(col) != 1:
        return None
    left = tuple(tuple(row[:d]) for row in g)
    right = tuple(tuple(row[d + 1:]) for row in g)
    if not left or not left[0] or len(left[0]) != len(right[0]):
        return None
    return left, right


def _fit_half_zero(pairs: Pairs, bg: int):
    table: Dict[Tuple[bool, bool], int] = {}
    for x, y in pairs:
        s = _split_zero(x)
        if s is None:
            return None
        a, b = s
        if _shape(a) != _shape(y) or _shape(b) != _shape(y):
            return None
        for ra, rb, ry in zip(a, b, y):
            for va, vb, vy in zip(ra, rb, ry):
                key = (va != 0, vb != 0)
                if table.setdefault(key, vy) != vy:
                    return None
    return table


def _apply_half_zero(table, g: Grid, bg: int):
    s = _split_zero(g)
    if s is None:
        return None, ["a divider or two equal halves"]
    a, b = s
    keys = {(va != 0, vb != 0) for ra, rb in zip(a, b)
            for va, vb in zip(ra, rb)}
    missing = sorted(k for k in keys if k not in table)
    if missing:
        return None, [f"half cells {k}" for k in missing]
    return tuple(tuple(table[(va != 0, vb != 0)]
                       for va, vb in zip(ra, rb))
                 for ra, rb in zip(a, b)), []


def _enclosed_regions(g: Grid, bg: int) -> List[Tuple[Tuple[int, int], ...]]:
    """The 4-connected regions of enclosed background cells."""
    inside = set(_enclosed(g, bg))
    seen = set()
    regions: List[Tuple[Tuple[int, int], ...]] = []
    for start in sorted(inside):
        if start in seen:
            continue
        stack, cells = [start], []
        seen.add(start)
        while stack:
            r, c = stack.pop()
            cells.append((r, c))
            for rr, cc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (rr, cc) in inside and (rr, cc) not in seen:
                    seen.add((rr, cc))
                    stack.append((rr, cc))
        regions.append(tuple(sorted(cells)))
    return regions


def _fit_enclosed_size(pairs: Pairs, bg: int):
    """Each enclosed background region is filled by a colour read from its
    cell count; when every demonstrated fill has one colour, that colour is
    the default for an unseen size."""
    m: Dict[int, int] = {}
    for x, y in pairs:
        if _shape(x) != _shape(y):
            return None
        regions = _enclosed_regions(x, bg)
        inside = {cell for reg in regions for cell in reg}
        for r, (rx, ry) in enumerate(zip(x, y)):
            for c, (a, b) in enumerate(zip(rx, ry)):
                if (r, c) not in inside and a != b:
                    return None
        for reg in regions:
            outs = {y[r][c] for r, c in reg}
            if len(outs) != 1:
                return None
            colour = outs.pop()
            if m.setdefault(len(reg), colour) != colour:
                return None
    values = list(m.values())
    default = values[0] if values and len(set(values)) == 1 else None
    return (m, default)


def _apply_enclosed_size(param, g: Grid, bg: int):
    m, default = param
    out = [list(row) for row in g]
    missing = set()
    for reg in _enclosed_regions(g, bg):
        size = len(reg)
        if size in m:
            colour = m[size]
        elif default is not None:
            colour = default
        else:
            missing.add(size)
            continue
        for r, c in reg:
            out[r][c] = colour
    if missing:
        return None, [f"enclosed region of size {k}" for k in sorted(missing)]
    return tuple(tuple(row) for row in out), []


def _fit_row_marker(pairs: Pairs, bg: int):
    """Each row has one non-background marker and becomes one solid colour;
    the colour is read from the marker's column."""
    m: Dict[int, int] = {}
    for x, y in pairs:
        if _shape(x) != _shape(y):
            return None
        for rx, ry in zip(x, y):
            cols = [c for c, v in enumerate(rx) if v != bg]
            if len(cols) != 1 or len(set(ry)) != 1:
                return None
            if m.setdefault(cols[0], ry[0]) != ry[0]:
                return None
    return m


def _apply_row_marker(m, g: Grid, bg: int):
    rows: List[Optional[Tuple[int, ...]]] = []
    missing = set()
    for row in g:
        cols = [c for c, v in enumerate(row) if v != bg]
        if len(cols) != 1:
            return None, ["one marker in every row"]
        col = cols[0]
        if col not in m:
            missing.add(col)
            rows.append(None)
        else:
            rows.append((m[col],) * len(row))
    if missing:
        return None, [f"marker column {c}" for c in sorted(missing)]
    return tuple(rows), []


def _neighbourhood_3x3(g: Grid, r: int, c: int, bg: int) -> Tuple[int, ...]:
    """The 3x3 neighbourhood of ``(r, c)`` in row order, cells outside the
    grid read as the background (Phase 495)."""
    h, w = _shape(g)
    return tuple(g[rr][cc] if 0 <= rr < h and 0 <= cc < w else bg
                 for rr in range(r - 1, r + 2) for cc in range(c - 1, c + 2))


def _fit_local_rule_3x3(pairs: Pairs, bg: int):
    """The candidate fitted 3x3 local background rule (Phase 495,
    ``COLOUR_INDUCTION_STUDY.md`` §18): shape kept, every non-background
    cell unchanged, and each background cell's output colour read from its
    3x3 neighbourhood key.  ``None`` when a demonstration breaks the shape,
    changes a non-background cell, or maps one key to two colours."""
    m: Dict[Tuple[int, ...], int] = {}
    for x, y in pairs:
        if _shape(x) != _shape(y):
            return None
        for r in range(len(x)):
            for c in range(len(x[0])):
                if x[r][c] != bg:
                    if y[r][c] != x[r][c]:
                        return None
                    continue
                k = _neighbourhood_3x3(x, r, c, bg)
                if m.setdefault(k, y[r][c]) != y[r][c]:
                    return None
    return m


def _apply_local_rule_3x3(m, g: Grid, bg: int):
    """Apply the candidate 3x3 local background rule; a background cell
    whose neighbourhood key the table lacks is unread and the output is
    ``None`` (Phase 495)."""
    missing = set()
    rows: List[Tuple[int, ...]] = []
    for r in range(len(g)):
        row: List[int] = []
        for c in range(len(g[0])):
            if g[r][c] != bg:
                row.append(g[r][c])
                continue
            k = _neighbourhood_3x3(g, r, c, bg)
            if k not in m:
                missing.add(k)
                row.append(bg)
            else:
                row.append(m[k])
        rows.append(tuple(row))
    if missing:
        return None, [f"3x3 neighbourhood {''.join(str(v) for v in k)}"
                      for k in sorted(missing)]
    return tuple(rows), []


#: The eight neighbour offsets of the structured local-rule class (Phase
#: 498, ``COLOUR_INDUCTION_STUDY.md`` §21), in fixed order.
_LOCAL_OFFSETS: Tuple[Tuple[int, int], ...] = (
    (-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))


def _local_neighbour(g: Grid, r: int, c: int, dr: int, dc: int,
                     bg: int) -> int:
    """The colour of the neighbour of ``(r, c)`` at offset ``(dr, dc)``, with
    a cell outside the grid read as the background (Phase 498)."""
    rr, cc = r + dr, c + dc
    if 0 <= rr < len(g) and 0 <= cc < len(g[0]):
        return g[rr][cc]
    return bg


def _fit_local_rule_small(pairs: Pairs, bg: int):
    """The candidate structured local-rule class (Phase 498,
    ``COLOUR_INDUCTION_STUDY.md`` §21): shape kept, every non-background cell
    unchanged, and background cells read by one of 728 structured rules over
    the eight neighbours -- ``copy`` (offset), ``shadow`` (offset, colour),
    ``trigger`` (offset, source colour, output colour) and ``count``
    (threshold, colour).  Returns the tuple of all consistent rules in the
    fixed order ``copy``, ``shadow``, ``trigger``, ``count``; ``None`` when
    none is consistent or a shape or non-background cell breaks."""
    for x, y in pairs:
        if _shape(x) != _shape(y):
            return None
        for r in range(len(x)):
            for c in range(len(x[0])):
                if x[r][c] != bg and y[r][c] != x[r][c]:
                    return None
    rules: List[Tuple[object, ...]] = []
    for dr, dc in _LOCAL_OFFSETS:
        ok = True
        for x, y in pairs:
            for r in range(len(x)):
                for c in range(len(x[0])):
                    if x[r][c] != bg:
                        continue
                    if y[r][c] != _local_neighbour(x, r, c, dr, dc, bg):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if ok:
            rules.append(("copy", dr, dc))
    for dr, dc in _LOCAL_OFFSETS:
        for col in range(1, 10):
            ok = True
            for x, y in pairs:
                for r in range(len(x)):
                    for c in range(len(x[0])):
                        if x[r][c] != bg:
                            continue
                        want = (col if _local_neighbour(x, r, c, dr, dc, bg)
                                != bg else bg)
                        if y[r][c] != want:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                rules.append(("shadow", dr, dc, col))
    for dr, dc in _LOCAL_OFFSETS:
        for a in range(1, 10):
            for col in range(1, 10):
                if a == col:
                    continue
                ok = True
                for x, y in pairs:
                    for r in range(len(x)):
                        for c in range(len(x[0])):
                            if x[r][c] != bg:
                                continue
                            want = (col if _local_neighbour(
                                x, r, c, dr, dc, bg) == a else bg)
                            if y[r][c] != want:
                                ok = False
                                break
                        if not ok:
                            break
                    if not ok:
                        break
                if ok:
                    rules.append(("trigger", dr, dc, a, col))
    for k in range(1, 9):
        for col in range(1, 10):
            ok = True
            for x, y in pairs:
                for r in range(len(x)):
                    for c in range(len(x[0])):
                        if x[r][c] != bg:
                            continue
                        n = sum(1 for a, b in _LOCAL_OFFSETS
                                if _local_neighbour(x, r, c, a, b, bg) != bg)
                        want = col if n >= k else bg
                        if y[r][c] != want:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                rules.append(("count", k, col))
    return tuple(rules) if rules else None


def _apply_local_rule_small(rules, g: Grid, bg: int):
    """Apply the candidate structured local-rule class: a background cell
    takes the colour every consistent rule predicts, or is unread (label
    ``local rule at r,c`` in row order) when the rules disagree and the
    output is ``None`` then (Phase 498)."""
    if not rules:
        return None, ["no structured local rule"]
    out = [list(row) for row in g]
    missing: set = set()
    for r in range(len(g)):
        for c in range(len(g[0])):
            if g[r][c] != bg:
                continue
            preds: set = set()
            for rule in rules:
                kind = rule[0]
                if kind == "copy":
                    preds.add(_local_neighbour(g, r, c, rule[1], rule[2], bg))
                elif kind == "shadow":
                    preds.add(rule[3] if _local_neighbour(
                        g, r, c, rule[1], rule[2], bg) != bg else bg)
                elif kind == "trigger":
                    preds.add(rule[4] if _local_neighbour(
                        g, r, c, rule[1], rule[2], bg) == rule[3] else bg)
                else:
                    n = sum(1 for dr, dc in _LOCAL_OFFSETS
                            if _local_neighbour(g, r, c, dr, dc, bg) != bg)
                    preds.add(rule[2] if n >= rule[1] else bg)
            if len(preds) != 1:
                missing.add((r, c))
            else:
                out[r][c] = next(iter(preds))
    if missing:
        return None, [f"local rule at {r},{c}" for r, c in sorted(missing)]
    return tuple(tuple(row) for row in out), []


class Family:
    """A fitted family: its fit, its application, and whether it always
    keeps the shape (for the invariant reading)."""

    __slots__ = ("name", "fit", "apply", "shape_keep")

    def __init__(self, name, fit, apply, shape_keep):
        self.name = name
        self.fit = fit
        self.apply = apply
        self.shape_keep = shape_keep


FITTED_LEGACY: Tuple[Family, ...] = (
    Family("colour_map", _fit_colour_map, _apply_colour_map, True),
    Family("recolour_by_size", _fit_recolour("size"), _apply_recolour("size"),
           True),
    Family("recolour_by_rank", _fit_recolour("rank"), _apply_recolour("rank"),
           True),
    Family("recolour_by_border", _fit_recolour("border"),
           _apply_recolour("border"), True),
    Family("enclosed_fill", _fit_fill, _apply_fill, True),
    Family("enclosed_fill_by_size", _fit_enclosed_size,
           _apply_enclosed_size, True),
    Family("half_logic_lr", _fit_halves("lr"), _apply_halves("lr"), False),
    Family("half_logic_tb", _fit_halves("tb"), _apply_halves("tb"), False),
    Family("row_marker_colour", _fit_row_marker, _apply_row_marker, True),
)

#: The Phase 495 local-rule candidate: measured, not shipped, so it is not in
#: :data:`FITTED` (``COLOUR_INDUCTION_STUDY.md`` §18).
CANDIDATE_FITTED: Family = Family("local_rule_3x3", _fit_local_rule_3x3,
                                  _apply_local_rule_3x3, True)

#: The Phase 498 structured local-rule candidate: measured, not shipped, so it
#: is not in :data:`FITTED` (``COLOUR_INDUCTION_STUDY.md`` §21).
CANDIDATE_SMALL: Family = Family("local_rule_small", _fit_local_rule_small,
                                 _apply_local_rule_small, True)

#: The Phase 504 zero-off half-logic family: measured and not shipped in §27,
#: shipped as the tenth fitted family in §28 (Phase 505).
CANDIDATE_HALF: Family = Family("half_logic_zero", _fit_half_zero,
                                _apply_half_zero, False)

#: The shipped fitted families: the nine of Phase 503 plus the Phase 505
#: zero-off half family (10 families).
FITTED: Tuple[Family, ...] = FITTED_LEGACY + (CANDIDATE_HALF,)


def _direct_fit(rule: Callable[[Grid, int], Grid]):
    """Fit for a rule with no parameters: it fits when it reproduces every
    demonstration output."""
    def fit(pairs: Pairs, bg: int):
        if not pairs:
            return None
        return True if all(rule(x, bg) == y for x, y in pairs) else None
    return fit


def _direct_apply(rule: Callable[[Grid, int], Grid]):
    def apply(_table, g: Grid, bg: int):
        return rule(g, bg), []
    return apply


#: Phase 506 candidate families: measured on the outside-of-vocabulary set and
#: not in ``FITTED``, ``operators()`` or ``chain_steps()``.
CANDIDATE_SHIFT: Family = Family("shift_right", _direct_fit(shift_right),
                                _direct_apply(shift_right), True)
CANDIDATE_CARRY: Family = Family("carry_right", _direct_fit(carry_right),
                                _direct_apply(carry_right), True)


# ── the invariant reading ──────────────────────────────────────────────────

def read_invariants(pairs: Pairs) -> Dict[str, bool]:
    """What every demonstration keeps: the colour counts, the colour set
    (no output colour its input lacks), the shape."""
    return {
        "counts_kept": all(_colours(x) == _colours(y) for x, y in pairs),
        "no_new_colour": all(set(_colours(y)) <= set(_colours(x))
                             for x, y in pairs),
        "shape_kept": all(_shape(x) == _shape(y) for x, y in pairs),
    }


def _skip_op(inv: Dict[str, bool], count_keep: bool, shape_keep: bool) -> bool:
    if not inv["no_new_colour"]:
        return True                       # no operator brings in a colour
    if count_keep and not inv["counts_kept"]:
        return True                       # GLM.ColourInduction.count_perm
    if shape_keep and not inv["shape_kept"]:
        return True
    return False


def invariant_breaks(pairs: Pairs, query: Grid,
                     output: Optional[Grid]) -> Tuple[str, ...]:
    """The demonstration invariants an output breaks on the query (Phase
    500): labels in fixed order ``shape``, ``counts``, ``new_colour`` for
    each of shape, colour counts and no new colour that every demonstration
    keeps (:func:`read_invariants`) and ``output`` breaks against ``query``;
    ``()`` when ``output`` is ``None``."""
    if output is None:
        return ()
    inv = read_invariants(pairs)
    breaks: List[str] = []
    if inv["shape_kept"] and _shape(output) != _shape(query):
        breaks.append("shape")
    if inv["counts_kept"] and _colours(output) != _colours(query):
        breaks.append("counts")
    if inv["no_new_colour"] and not (set(_colours(output))
                                     <= set(_colours(query))):
        breaks.append("new_colour")
    return tuple(breaks)


def refute_by_invariant(pairs: Pairs, query: Grid,
                        reading: Dict[str, object]) -> Dict[str, object]:
    """The reading with every fully read survivor removed whose output
    breaks a demonstration invariant on the query (Phase 500).  A survivor
    with an unread label, a survivor with no output and a survivor with no
    break are kept; ``refuted`` lists the removed survivors in survivor
    order as ``{name, kind, breaks}``.  ``read_task`` and ``verdict`` are
    unchanged."""
    surv: List[Survivor] = reading["survivors"]   # type: ignore[assignment]
    kept: List[Survivor] = []
    refuted: List[Dict[str, object]] = []
    for s in surv:
        if s.unread or s.output is None:
            kept.append(s)
            continue
        breaks = invariant_breaks(pairs, query, s.output)
        if breaks:
            refuted.append({"name": s.name, "kind": s.kind,
                            "breaks": list(breaks)})
        else:
            kept.append(s)
    out = dict(reading)
    out["survivors"] = kept
    out["refuted"] = refuted
    return out


# ── reading a task ─────────────────────────────────────────────────────────

class Survivor:
    """A hypothesis that fits every demonstration, with its output on the
    query, what it left unread there, and whether it is tested."""

    __slots__ = ("name", "kind", "output", "unread", "tested")

    def __init__(self, name, kind, output, unread, tested):
        self.name = name
        self.kind = kind          # "operator", "steps" or "fitted"
        self.output = output
        self.unread = unread
        self.tested = tested


def _same(fn: Callable[[Grid], Optional[Grid]], pairs: Pairs) -> bool:
    for x, y in pairs:
        if fn(x) != y:
            return False
    return True


def _loo_tested(fam: Family, pairs: Pairs, bg: int) -> bool:
    """The span rule: fitted to every demonstration but one, the family
    reproduces the one left out."""
    for i in range(len(pairs)):
        rest = list(pairs[:i]) + list(pairs[i + 1:])
        if not rest:
            continue
        p = fam.fit(rest, bg)
        if p is None:
            continue
        out, unread = fam.apply(p, pairs[i][0], bg)
        if not unread and out == pairs[i][1]:
            return True
    return False


def _chain_reading(pairs: Pairs, query: Grid, bg: int, inv: Dict[str, bool],
                   bound: int = CHAIN_STEP_BOUND, invariant: bool = True
                   ) -> Dict[str, object]:
    """The bounded chain ladder: chains of ``CHAIN_MIN_STEPS`` to
    ``CHAIN_MAX_STEPS`` costed steps, deepened one step at a time.

    Every extension tried at every step is counted (``tried``), and the
    figures keep the distinct states kept after each step (``ladder``).  A
    partial chain is merged with another when both have the same output on
    every demonstration input and on the query (an exact merge).  When a step
    raises the frontier above ``bound`` states the tier stops and discards its
    readings (``bounded``), so a truncated search never answers.  The
    invariant reading skips the whole tier when no cell-permutation chain can
    fit (a chain keeps the colour counts and adds no colour; shape is not
    checked because a turn or transpose changes a shape), counting one
    skipped hypothesis.  """
    figures: Dict[str, object] = {
        "ran": True, "lower_status": "unsolved", "skipped": 0,
        "tried": 0, "bounded": False, "max_states": 0, "ladder": [],
        "survivors": [], "chains": [],
    }
    if invariant and _skip_op(inv, True, False):
        figures["skipped"] = 1
        return figures
    steps = chain_steps()
    demos_in = [x for x, _ in pairs]
    demos_out = tuple(y for _, y in pairs)
    seen: set = set()
    frontier: List[Tuple[Tuple[str, ...], Tuple[Grid, ...], Grid]] = []
    tried = 0
    ladder: List[List[int]] = []
    max_states = 0
    bounded = False
    survivors: List[Survivor] = []
    chains: List[str] = []
    for op in steps:
        tried += 1
        outs = tuple(op.run(x, bg) for x in demos_in)
        q = op.run(query, bg)
        if any(g is None for g in outs) or q is None:
            continue
        key = (outs, q)
        if key in seen:
            continue
        seen.add(key)
        frontier.append(((op.name,), outs, q))
    max_states = max(max_states, len(frontier))
    ladder.append([1, len(frontier), tried])
    if len(frontier) > bound:
        bounded = True
    depth = 2
    while not bounded and depth <= CHAIN_MAX_STEPS:
        before = tried
        nxt: List[Tuple[Tuple[str, ...], Tuple[Grid, ...], Grid]] = []
        for names, outs, q in frontier:
            for op in steps:
                tried += 1
                outs2 = tuple(op.run(g, bg) for g in outs)
                if any(g is None for g in outs2):
                    continue
                q2 = op.run(q, bg)
                if q2 is None:
                    continue
                key = (outs2, q2)
                if key in seen:
                    continue
                seen.add(key)
                nm = names + (op.name,)
                if outs2 == demos_out and depth >= CHAIN_MIN_STEPS:
                    label = " then ".join(nm)
                    survivors.append(Survivor(label, "chain", q2, [], True))
                    chains.append(label)
                nxt.append((nm, outs2, q2))
        max_states = max(max_states, len(nxt))
        ladder.append([depth, len(nxt), tried - before])
        if len(nxt) > bound:
            bounded = True
            break
        frontier = nxt
        depth += 1
        if not frontier:
            break
    if bounded:
        survivors = []
        chains = []
    figures.update({
        "tried": tried, "bounded": bounded, "max_states": max_states,
        "ladder": ladder, "survivors": survivors, "chains": chains,
    })
    return figures


def read_task(pairs: Pairs, query: Grid, invariant: bool = True,
              fitted: Optional[Sequence[Family]] = None
              ) -> Dict[str, object]:
    """Every survivor of the vocabulary on these demonstrations, with its
    output on the query; the invariants read and the hypotheses they let the
    solver skip.  The verdict is :func:`verdict`'s.  ``fitted`` is the fitted
    families to try; ``None`` means the shipped :data:`FITTED` (Phase 495)."""
    bg = background(pairs, query)
    inv = read_invariants(pairs)
    ops = operators()
    skipped = 0
    tried = 0
    survivors: List[Survivor] = []

    # outputs of every operator on every demonstration input, computed once
    inputs = [x for x, _ in pairs]
    cache: Dict[Tuple[str, int], Optional[Grid]] = {}

    def run(op: Operator, i: int) -> Optional[Grid]:
        key = (op.name, i)
        if key not in cache:
            g = inputs[i]
            cache[key] = op.run(g, bg) if g is not None else None
        return cache[key]

    def fits_single(op: Operator) -> bool:
        return all(run(op, i) == y for i, (_, y) in enumerate(pairs))

    for op in ops:
        if invariant and _skip_op(inv, op.count_keep, op.shape_keep):
            skipped += 1
            continue
        tried += 1
        if fits_single(op):
            survivors.append(Survivor(op.name, "operator", op.run(query, bg),
                                      [], True))

    firsts = [o for o in ops if o.name != "identity" and o.composes]
    for a in firsts:
        mids = None
        for b in firsts:
            if invariant and _skip_op(inv, a.count_keep and b.count_keep,
                                      a.shape_keep and b.shape_keep):
                skipped += 1
                continue
            tried += 1
            if mids is None:
                mids = [run(a, i) for i in range(len(pairs))]
            ok = True
            for m, (_, y) in zip(mids, pairs):
                if m is None or b.run(m, bg) != y:
                    ok = False
                    break
            if ok:
                q = a.run(query, bg)
                survivors.append(Survivor(f"{a.name} then {b.name}", "steps",
                                          None if q is None else b.run(q, bg),
                                          [], True))

    for fam in (FITTED if fitted is None else tuple(fitted)):
        if invariant and fam.shape_keep and not inv["shape_kept"]:
            skipped += 1
            continue
        tried += 1
        p = fam.fit(pairs, bg)
        if p is None:
            continue
        out, unread = fam.apply(p, query, bg)
        survivors.append(Survivor(fam.name, "fitted", out, list(unread),
                                  _loo_tested(fam, pairs, bg)))
    chain: Dict[str, object] = {"ran": False}
    if not survivors:
        chain = _chain_reading(pairs, query, bg, inv, invariant=invariant)
        if chain.get("skipped"):
            skipped += 1
        survivors.extend(chain["survivors"])
    return {"background": bg, "invariants": inv, "survivors": survivors,
            "skipped_by_invariant": skipped, "tried": tried,
            "demonstrations": len(pairs), "chain": chain}


def verdict(reading: Dict[str, object], *, span_rule: bool = True,
            unread_rule: bool = True, gate: bool = True) -> Dict[str, object]:
    """The gate over a reading.  ``span_rule=False`` counts a fitted family as
    tested by its fit; ``unread_rule=False`` sets aside a survivor with an
    unread parameter (the first take); ``gate=False`` is the eager control,
    the first survivor with an output answers."""
    surv: List[Survivor] = reading["survivors"]   # type: ignore[assignment]
    base = {"survivors": [s.name for s in surv],
            "background": reading["background"],
            "skipped_by_invariant": reading["skipped_by_invariant"],
            "tried": reading["tried"]}
    if not surv:
        return dict(base, status="unsolved", answer=None)
    if not gate:
        for s in surv:
            if s.output is not None:
                return dict(base, status="answered", answer=s.output,
                            by=s.name)
        return dict(base, status="undefined", answer=None)
    unread = [s for s in surv if s.unread]
    if unread and unread_rule:
        return dict(base, status="unread", answer=None,
                    unread={s.name: list(s.unread) for s in unread})
    live = [s for s in surv if not s.unread]
    if not live:
        return dict(base, status="unread", answer=None,
                    unread={s.name: list(s.unread) for s in unread})
    outs = [s.output for s in live]
    if all(o is None for o in outs):
        return dict(base, status="undefined", answer=None)
    distinct = {o for o in outs}
    if len(distinct) > 1:
        return dict(base, status="ambiguous", answer=None,
                    answers=sorted(grid_text(o) for o in distinct))
    tested = [s.name for s in live
              if s.tested or (not span_rule and s.kind == "fitted")]
    if not tested:
        return dict(base, status="untested", answer=None,
                    candidate=outs[0])
    return dict(base, status="answered", answer=outs[0], tested=tested)


def solve(pairs: Pairs, query: Grid, **kw) -> Dict[str, object]:
    """Read the task and give the gate's verdict (keywords as
    :func:`verdict`)."""
    if not pairs:
        return {"status": "unsolved", "answer": None, "survivors": [],
                "background": 0, "skipped_by_invariant": 0, "tried": 0}
    return verdict(read_task(pairs, query), **kw)


# ── asking for the separating example ─────────────────────────────────────

def candidate_pool(pairs: Pairs, query: Grid,
                   bg: Optional[int] = None) -> List[Grid]:
    """The declared pool of further inputs, in a fixed order, without
    repeats, never the query or a demonstration input (Phase 482).

    The blank grid of the query's shape; one cell set to the first
    non-background colour at the four corners and the centre; the query with
    one non-background cell set to the background (the first eight in
    reading order); the query with one cell toggled between the background
    and the first non-background colour (the first eight cells in reading
    order)."""
    bg = background(pairs, query) if bg is None else bg
    h, w = _shape(query)
    mark = 1 if bg != 1 else 2
    seen = {query} | {x for x, _ in pairs}
    pool: List[Grid] = []

    def add(g) -> None:
        grid = tuple(tuple(row) for row in g)
        if grid not in seen and grid not in pool:
            pool.append(grid)

    blank = [[bg] * w for _ in range(h)]
    for r, c in ((0, 0), (0, w - 1), (h - 1, 0), (h - 1, w - 1),
                 (h // 2, w // 2)):
        g = [row[:] for row in blank]
        g[r][c] = mark
        add(g)
    cells = [(r, c) for r in range(h) for c in range(w)]
    nonbg = [(r, c) for r, c in cells if query[r][c] != bg]
    for r, c in nonbg[:8]:
        g = [list(row) for row in query]
        g[r][c] = bg
        add(g)
    for r, c in cells[:8]:
        g = [list(row) for row in query]
        g[r][c] = mark if g[r][c] == bg else bg
        add(g)
    return pool


def fallback_pool(pairs: Pairs, query: Grid,
                  bg: Optional[int] = None) -> List[Grid]:
    """The declared two-grid fallback pool, used only when
    :func:`candidate_pool` holds no usable grid (Phase 484).

    ``c1`` is the first non-background colour of the query in reading order,
    or the phase 482 mark (1, or 2 when the background is 1) when the query
    has no non-background cell; ``c2`` is the first colour in 1..9 that is
    neither the background nor ``c1``.  The two grids of the query's shape
    are the background with (F1) two adjacent cells set to ``c1`` and (F2)
    the same two cells set to ``c1`` then ``c2``; the cell pair is (0, 0)
    and (0, 1) when the width is at least 2, else (0, 0) and (1, 0).  A grid
    with fewer than two cells gives no probe; the query, a demonstration
    input and a repeat are skipped."""
    bg = background(pairs, query) if bg is None else bg
    h, w = _shape(query)
    cells = [(r, c) for r in range(h) for c in range(w)]
    c1 = None
    for r, c in cells:
        if query[r][c] != bg:
            c1 = query[r][c]
            break
    if c1 is None:
        c1 = 1 if bg != 1 else 2
    c2 = next(v for v in range(1, 10) if v not in (bg, c1))
    seen = {query} | {x for x, _ in pairs}
    out: List[Grid] = []

    def add(g) -> None:
        grid = tuple(tuple(row) for row in g)
        if grid not in seen and grid not in out:
            out.append(grid)

    if h * w >= 2:
        pos = ((0, 0), (0, 1)) if w >= 2 else ((0, 0), (1, 0))
        g = [[bg] * w for _ in range(h)]
        for r, c in pos:
            g[r][c] = c1
        add(g)
        g = [[bg] * w for _ in range(h)]
        g[pos[0][0]][pos[0][1]] = c1
        g[pos[1][0]][pos[1][1]] = c2
        add(g)
    return out


def _outcome_info(reading: Dict[str, object], pairs: Pairs, bg: int,
                  fitted=None):
    """A function giving one survivor's reply and missing labels on a grid.

    The reply is its output grid or ``None`` (no output, including an unread
    fitted parameter); the labels are the fitted family's missing labels on
    that grid (empty for an operator and when the family can give an
    output).  Phase 483.  ``fitted`` is the fitted family list, default the
    shipped ``FITTED`` (Phase 496)."""
    ops = {o.name: o for o in operators()}
    fams = {f.name: f for f in (FITTED if fitted is None else tuple(fitted))}
    cached: Dict[str, object] = {}

    def info(s: Survivor, g: Grid) -> Tuple[Optional[Grid], List[str]]:
        if s.kind == "operator":
            return ops[s.name].run(g, bg), []
        if s.kind == "steps":
            a, b = s.name.split(" then ")
            m = ops[a].run(g, bg)
            return (None if m is None else ops[b].run(m, bg)), []
        fam = fams[s.name]
        if s.name not in cached:
            cached[s.name] = fam.fit(pairs, bg)
        out_grid, unread = fam.apply(cached[s.name], g, bg)
        if unread:
            return None, list(unread)
        return out_grid, []

    return info


def _outcome_fn(reading: Dict[str, object], pairs: Pairs, bg: int,
                fitted=None):
    """A function giving one survivor's reply on a grid: its output grid or
    ``None`` (no output, including an unread fitted parameter).  ``fitted``
    is passed to :func:`_outcome_info` (Phase 496)."""
    info = _outcome_info(reading, pairs, bg, fitted)

    def out(s: Survivor, g: Grid) -> Optional[Grid]:
        return info(s, g)[0]

    return out


def _pick_choice(surv: List[Survivor], info, on_query: List[Optional[Grid]],
                 candidates: List[Grid]):
    """The Phase 483 best usable candidate over ``candidates``, or
    ``None`` when none splits the survivors or triggers a query unread
    label."""
    best = None
    for idx, x in enumerate(candidates):
        reps: List[Optional[Grid]] = []
        full = 0
        hits = 0
        for s in surv:
            reply, missing = info(s, x)
            reps.append(reply)
            if s.unread:
                qmiss = set(s.unread)
                miss = set(missing)
                hits += len(miss & qmiss)
                if qmiss and qmiss <= miss:
                    full += 1
        distinct = len(set(reps))
        separates = distinct >= 2
        if not separates and hits == 0:
            continue
        if separates:
            blocks: Dict[Optional[Grid], List[int]] = {}
            for i, reply in enumerate(reps):
                blocks.setdefault(reply, []).append(i)
            worst_answers = max(len({on_query[i] for i in b})
                                for b in blocks.values())
            worst_size = max(len(b) for b in blocks.values())
            key = (-full, -hits,
                   0 if worst_answers == 1 else 1,
                   worst_answers, worst_size, -distinct, idx)
            choice_info = {"separates": True, "splits": distinct,
                           "worst_answers": worst_answers,
                           "worst_survivors": worst_size, "reads": full,
                           "hits": hits, "decides": worst_answers == 1}
        else:
            key = (-full, -hits, 1, 0, 0, 0, idx)
            choice_info = {"separates": False, "splits": distinct,
                           "worst_answers": None,
                           "worst_survivors": len(surv), "reads": full,
                           "hits": hits, "decides": False}
        if best is None or key < best[0]:
            best = (key, x, choice_info)
    return best


def _governed_choice(fams: Tuple[Family, ...], pairs: Pairs, query: Grid,
                     reading: Dict[str, object]
                     ) -> Optional[Dict[str, object]]:
    """The governed choice of an ``untested`` reading, in the ask-choice
    shape (Phase 505)."""
    g = governed_ask_choice(pairs, query, reading, fitted=fams)
    if g is None:
        return None
    return {"input": g["input"], "survivors": g["survivors"],
            "reads": g["reads"], "separates": False, "splits": 0,
            "hits": 0, "decides": False, "governed": True}


def ask_choice(pairs: Pairs, query: Grid,
               reading: Optional[Dict[str, object]] = None,
               fallback: bool = True,
               count_probes: bool = True,
               governed_probes: bool = True,
               fitted: Optional[Sequence[Family]] = None
               ) -> Optional[Dict[str, object]]:
    """The one further input to ask about, or ``None`` when the pool has no
    separating or reading input.

    A candidate triggers an unread parameter the query needs when a fitted
    survivor's missing labels on the candidate meet that survivor's unread
    labels on the query; a survivor is fully read there when every label it
    lacks on the query is triggered.  A candidate is usable when the
    survivors split on it (at least two distinct replies, no output counted
    as a reply) or it triggers at least one query unread label.  The choice
    is the smallest key: the most fully read survivors, then the most labels
    hit, then a splitting candidate whose every reply block decides the
    query, then the fewest worst query answers and smallest worst block and
    most distinct replies (0, 0 and 0 for a non-splitting candidate), then
    pool order (Phase 483).

    By default (``count_probes=True``, Phase 503) the declared count-probe
    ordering of §25 is used: :func:`_pick_choice` runs once over
    ``count_probe_pool + candidate_pool + fallback_pool`` (over
    ``count_probe_pool + candidate_pool`` when ``fallback`` is false), which
    equals :func:`count_ask_choice` when ``fallback`` is true.  With
    ``count_probes=False`` the legacy Phase 484 choice is reproduced:
    :func:`_pick_choice` over :func:`candidate_pool`, and only when that
    gives no usable grid and ``fallback`` is on, over :func:`fallback_pool`.

    ``fitted`` is the fitted family list (default the shipped :data:`FITTED`,
    now 10 families).  With ``governed_probes=True`` (Phase 505 default) an
    ``untested`` reading returns the wrapped governed choice of
    :func:`governed_ask_choice`; ``governed_probes=False`` keeps the Phase
    503 behaviour."""
    fams = tuple(FITTED if fitted is None else fitted)
    if reading is None:
        reading = read_task(pairs, query, fitted=fams)
    if governed_probes and verdict(reading)["status"] == "untested":
        return _governed_choice(fams, pairs, query, reading)
    surv: List[Survivor] = reading["survivors"]   # type: ignore[assignment]
    if not surv:
        return None
    bg = int(reading["background"])             # type: ignore[arg-type]
    info = _outcome_info(reading, pairs, bg, fitted=fams)
    on_query = [info(s, query)[0] for s in surv]
    if count_probes:
        pool = count_probe_pool(pairs, query, bg) \
            + candidate_pool(pairs, query, bg)
        if fallback:
            pool = pool + fallback_pool(pairs, query, bg)
        best = _pick_choice(surv, info, on_query, pool)
    else:
        best = _pick_choice(surv, info, on_query,
                            candidate_pool(pairs, query, bg))
        if best is None and fallback:
            best = _pick_choice(surv, info, on_query,
                                fallback_pool(pairs, query, bg))
    if best is None:
        return None
    _key, x, chosen = best
    return dict(chosen, input=x, survivors=len(surv))


def ask_text(pairs: Pairs, query: Grid,
             reading: Optional[Dict[str, object]] = None,
             count_probes: bool = True,
             governed_probes: bool = True,
             fitted: Optional[Sequence[Family]] = None
             ) -> Tuple[str, Optional[Dict[str, object]]]:
    """The sentence ``tool induce`` adds to an ambiguous, unread or untested
    refusal, and the choice behind it (``None`` when the pool has none)."""
    choice = ask_choice(pairs, query, reading, count_probes=count_probes,
                        governed_probes=governed_probes, fitted=fitted)
    if choice is None:
        return ("no grid of the declared pool separates the fitting "
                "hypotheses or reads the parameter the query needs, so no "
                "single further example is suggested"), None
    x = grid_text(choice["input"])             # type: ignore[arg-type]
    if choice.get("governed"):
        return (f"to read it, give the output for {x} -- the fitting "
                "hypotheses are untested by their demonstrations and agree "
                "there, so the reply tests the fit"), choice
    if choice["separates"]:
        if choice["decides"]:
            tail = "whatever its reply, the query is then decided"
        else:
            tail = (f"its reply leaves at most {choice['worst_survivors']} "
                    f"of the {choice['survivors']} fitting hypotheses")
        return (f"to settle it, give the output for {x} -- the fitting "
                f"hypotheses split {choice['splits']} ways there (no output "
                f"counts as a reply of its own), and {tail}"), choice
    return (f"to read it, give the output for {x} -- a fitted hypothesis "
            "that fits every demonstration lacks a parameter there that the "
            "query needs, and the output reads it"), choice


def ask_loop(pairs: Pairs, query: Grid,
             oracle: Callable[[Grid], Optional[Grid]],
             max_asks: int = 3, fallback: bool = True,
             count_probes: bool = True,
             governed_probes: bool = True,
             fitted: Optional[Sequence[Family]] = None
             ) -> Dict[str, object]:
    """Solve, and while the verdict is ``ambiguous``, ``unread`` or (with
    ``governed_probes=True``, the Phase 505 default) ``untested``, ask the
    oracle for the chosen input's reply, up to ``max_asks`` times.

    A grid reply is added as a new demonstration and the task is read afresh.
    A no-output reply keeps only the survivors that also give no output on
    the asked grid, since the true rule has none there.  ``count_probes``
    selects the shipped count-probe ordering (default) or the legacy Phase
    484 choice (``False``, for historical controls); ``governed_probes=False``
    keeps the Phase 503 ask, and ``fitted`` defaults to the shipped
    :data:`FITTED`."""
    fams = tuple(FITTED if fitted is None else fitted)
    demos = list(pairs)
    reading = read_task(demos, query, fitted=fams)
    r = verdict(reading)
    asks: List[Dict[str, object]] = []
    no_input = False
    while (r["status"] in ("ambiguous", "unread")
           or (governed_probes and r["status"] == "untested")) \
            and len(asks) < max_asks:
        choice = ask_choice(demos, query, reading, fallback=fallback,
                            count_probes=count_probes,
                            governed_probes=governed_probes, fitted=fams)
        if choice is None:
            no_input = True
            break
        x: Grid = choice["input"]                 # type: ignore[assignment]
        bg = int(reading["background"])           # type: ignore[arg-type]
        before_surv: List[Survivor] = reading["survivors"]   # type: ignore[assignment]
        info = _outcome_info(reading, demos, bg, fitted=fams)
        triggered: Dict[str, List[str]] = {}
        for s in before_surv:
            if not s.unread:
                continue
            _reply, missing = info(s, x)
            hit = sorted(set(missing) & set(s.unread))
            if hit:
                triggered[s.name] = hit
        y = oracle(x)
        before = len(before_surv)
        if y is None:
            out = _outcome_fn(reading, demos, bg, fitted=fams)
            keep = [s for s in before_surv if out(s, x) is None]
            reading = dict(reading, survivors=keep)
            r = verdict(reading)
        else:
            demos = demos + [(x, y)]
            reading = read_task(demos, query, fitted=fams)
            r = verdict(reading)
        after_unread = {s.name for s in reading["survivors"]   # type: ignore[union-attr]
                        if s.unread}
        resolved = (sorted(name for name in triggered
                           if name not in after_unread)
                    if y is not None else [])
        asks.append({
            "input": grid_text(x),
            "reply": None if y is None else grid_text(y),
            "separates": choice["separates"],
            "splits": choice["splits"],
            "reads": choice["reads"],
            "hits": choice["hits"],
            "triggered": triggered,
            "resolved": resolved,
            "before": before,
            "after": len(reading["survivors"]),   # type: ignore[arg-type]
            "status": r["status"],
        })
    return {"status": r["status"], "answer": r.get("answer"),
            "asks": asks, "no_input": no_input,
            "survivors": [s.name for s in reading["survivors"]],
            "demonstrations": len(demos)}


def count_probe_pool(pairs: Pairs, query: Grid,
                     bg: Optional[int] = None) -> List[Grid]:
    """The declared single-colour count probes (Phase 502,
    ``COLOUR_INDUCTION_STUDY.md`` §25).

    Let ``c`` be the first non-background colour of the query in reading
    order; an all-background query gives an empty pool.  The grids are 3x3
    of the background with cells of colour ``c`` at three fixed position
    sets, in this order: ``(0,0), (0,1), (2,2)`` (2 objects, 3 cells),
    ``(0,0), (0,2), (2,2)`` (3 objects, 3 cells) and ``(0,0), (0,2)`` (2
    objects, 2 cells).  The query, a demonstration input and a repeat grid
    are skipped."""
    bg = background(pairs, query) if bg is None else bg
    c = None
    for row in query:
        for v in row:
            if v != bg:
                c = v
                break
        if c is not None:
            break
    if c is None:
        return []
    shapes = (
        ((0, 0), (0, 1), (2, 2)),
        ((0, 0), (0, 2), (2, 2)),
        ((0, 0), (0, 2)),
    )
    seen = {query} | {x for x, _ in pairs}
    out: List[Grid] = []
    for pos in shapes:
        g = [[bg] * 3 for _ in range(3)]
        for r, cc in pos:
            g[r][cc] = c
        grid = tuple(tuple(row) for row in g)
        if grid not in seen and grid not in out:
            out.append(grid)
    return out


def count_ask_choice(pairs: Pairs, query: Grid,
                     reading: Optional[Dict[str, object]] = None,
                     bg: Optional[int] = None
                     ) -> Optional[Dict[str, object]]:
    """The Phase 502 declared choice: the Phase 483 :func:`_pick_choice`
    over the declared candidate list with the count probes ahead of the
    existing pools -- ``count_probe_pool + candidate_pool + fallback_pool``
    -- returning the :func:`ask_choice` shape or ``None``."""
    if reading is None:
        reading = read_task(pairs, query)
    surv: List[Survivor] = reading["survivors"]   # type: ignore[assignment]
    if not surv:
        return None
    bg = int(reading["background"]) if bg is None else bg  # type: ignore[arg-type]
    info = _outcome_info(reading, pairs, bg)
    on_query = [info(s, query)[0] for s in surv]
    best = _pick_choice(
        surv, info, on_query,
        count_probe_pool(pairs, query, bg)
        + candidate_pool(pairs, query, bg)
        + fallback_pool(pairs, query, bg))
    if best is None:
        return None
    _key, x, chosen = best
    return dict(chosen, input=x, survivors=len(surv))


def count_ask_loop(pairs: Pairs, query: Grid,
                   oracle: Callable[[Grid], Optional[Grid]],
                   max_asks: int = 3) -> Dict[str, object]:
    """Solve, and while the verdict is ``ambiguous`` or ``unread`` ask the
    oracle for the grid of :func:`count_ask_choice`, up to ``max_asks``
    times (Phase 502, ``COLOUR_INDUCTION_STUDY.md`` §25).  The rules are
    :func:`ask_loop`'s: a grid reply is added as a new demonstration and the
    task is read afresh; a no-output reply keeps only the survivors that also
    give no output on the asked grid and adds no demonstration; ``no_input``
    is set when no choice is left.  The shipped ask functions now default to
    this count-probe ordering (Phase 503); this control keeps the Phase 502
    count path."""
    demos = list(pairs)
    reading = read_task(demos, query)
    r = verdict(reading)
    asks: List[Dict[str, object]] = []
    no_input = False
    while r["status"] in ("ambiguous", "unread") and len(asks) < max_asks:
        choice = count_ask_choice(demos, query, reading)
        if choice is None:
            no_input = True
            break
        x: Grid = choice["input"]                 # type: ignore[assignment]
        bg = int(reading["background"])           # type: ignore[arg-type]
        before_surv: List[Survivor] = reading["survivors"]   # type: ignore[assignment]
        info = _outcome_info(reading, demos, bg)
        triggered: Dict[str, List[str]] = {}
        for s in before_surv:
            if not s.unread:
                continue
            _reply, missing = info(s, x)
            hit = sorted(set(missing) & set(s.unread))
            if hit:
                triggered[s.name] = hit
        y = oracle(x)
        before = len(before_surv)
        if y is None:
            out = _outcome_fn(reading, demos, bg)
            keep = [s for s in before_surv if out(s, x) is None]
            reading = dict(reading, survivors=keep)
            r = verdict(reading)
        else:
            demos = demos + [(x, y)]
            reading = read_task(demos, query)
            r = verdict(reading)
        after_unread = {s.name for s in reading["survivors"]   # type: ignore[union-attr]
                        if s.unread}
        resolved = (sorted(name for name in triggered
                           if name not in after_unread)
                    if y is not None else [])
        asks.append({
            "input": grid_text(x),
            "reply": None if y is None else grid_text(y),
            "separates": choice["separates"],
            "splits": choice["splits"],
            "reads": choice["reads"],
            "hits": choice["hits"],
            "triggered": triggered,
            "resolved": resolved,
            "before": before,
            "after": len(reading["survivors"]),   # type: ignore[arg-type]
            "status": r["status"],
        })
    return {"status": r["status"], "answer": r.get("answer"),
            "asks": asks, "no_input": no_input,
            "survivors": [s.name for s in reading["survivors"]],
            "demonstrations": len(demos)}


def governed_probe_pool(pairs: Pairs, query: Grid,
                        bg: Optional[int] = None) -> List[Grid]:
    """The Phase 504 ordered probe pool for an ``untested`` reading:
    :func:`candidate_pool` then :func:`fallback_pool` then
    :func:`count_probe_pool`, in that fixed order, duplicates removed."""
    bg = background(pairs, query) if bg is None else bg
    out: List[Grid] = []
    seen = set()
    for g in (candidate_pool(pairs, query, bg)
              + fallback_pool(pairs, query, bg)
              + count_probe_pool(pairs, query, bg)):
        if g not in seen:
            seen.add(g)
            out.append(g)
    return out


def governed_ask_choice(pairs: Pairs, query: Grid,
                        reading: Optional[Dict[str, object]] = None,
                        fitted: Optional[Sequence[Family]] = None
                        ) -> Optional[Dict[str, object]]:
    """The Phase 504 readable fitted probe: for an ``untested`` reading, the
    first grid of :func:`governed_probe_pool` where every live fitted
    survivor is fully read and all predicted outputs agree.  Returns
    ``{"input", "survivors", "reads"}`` or ``None``; the shipped ask is not
    changed."""
    fams = tuple(FITTED if fitted is None else fitted)
    if reading is None:
        reading = read_task(pairs, query, fitted=fams)
    if verdict(reading)["status"] != "untested":
        return None
    surv: List[Survivor] = reading["survivors"]   # type: ignore[assignment]
    if not surv:
        return None
    live = [s for s in surv if not s.unread]
    if not live or any(s.output is None for s in live):
        return None
    fmap = {f.name: f for f in fams}
    if any(s.name not in fmap for s in surv):
        return None
    bg = int(reading["background"])             # type: ignore[arg-type]
    for x in governed_probe_pool(pairs, query, bg):
        outs = []
        ok = True
        for s in live:
            fam = fmap[s.name]
            p = fam.fit(pairs, bg)
            if p is None:
                ok = False
                break
            out, unread = fam.apply(p, x, bg)
            if out is None or unread:
                ok = False
                break
            outs.append(out)
        if ok and len(set(outs)) == 1:
            return {"input": x, "survivors": len(surv), "reads": len(live)}
    return None


def governed_ask_loop(pairs: Pairs, query: Grid,
                      oracle: Callable[[Grid], Optional[Grid]],
                      max_asks: int = 3,
                      fitted: Optional[Sequence[Family]] = None
                      ) -> Dict[str, object]:
    """The Phase 504 probe loop: while the verdict is ``untested``, ask the
    oracle for the grid of :func:`governed_ask_choice`, add a grid reply as
    a demonstration and read afresh, up to ``max_asks`` times.  A no-output
    reply removes every survivor (all are fully read and predicted an
    output) and ends ``unsolved`` without a new demonstration.  The shipped
    ask is unchanged."""
    fams = tuple(FITTED if fitted is None else fitted)
    demos = list(pairs)
    reading = read_task(demos, query, fitted=fams)
    r = verdict(reading)
    start_status = r["status"]
    asks: List[Dict[str, object]] = []
    no_input = False
    while r["status"] == "untested" and len(asks) < max_asks:
        choice = governed_ask_choice(demos, query, reading, fitted=fams)
        if choice is None:
            no_input = True
            break
        x: Grid = choice["input"]                 # type: ignore[assignment]
        before = len(reading["survivors"])        # type: ignore[arg-type]
        y = oracle(x)
        if y is None:
            asks.append({"input": grid_text(x), "reply": None,
                         "before": before, "after": 0,
                         "status": "no_output"})
            reading = dict(reading, survivors=[])
            r = verdict(reading)
            break
        demos = demos + [(x, y)]
        reading = read_task(demos, query, fitted=fams)
        r = verdict(reading)
        asks.append({"input": grid_text(x), "reply": grid_text(y),
                     "before": before,
                     "after": len(reading["survivors"]),  # type: ignore[arg-type]
                     "status": r["status"]})
    return {"status": r["status"], "answer": r.get("answer"),
            "start_status": start_status, "asks": asks,
            "no_input": no_input,
            "survivors": [s.name for s in reading["survivors"]],
            "tested": r.get("tested", []),
            "demonstrations": len(demos)}


def local_rule_pool(pairs: Pairs, query: Grid,
                    bg: Optional[int] = None) -> List[Grid]:
    """The declared probe grids for the unread 3x3 neighbourhoods of the
    local-rule candidate on the query (Phase 496,
    ``COLOUR_INDUCTION_STUDY.md`` §19).

    One 3x3 grid per unread neighbourhood key the candidate lacks on a
    background cell of the query, in sorted key order: the grid whose three
    rows are the key's three rows.  The centre cell of that grid is
    background (a key of a background cell has the background at its
    centre), so its 3x3 neighbourhood is exactly that key.  The query, a
    demonstration input and a repeat grid are skipped.  The pool is empty
    when the candidate does not fit the demonstrations."""
    bg = background(pairs, query) if bg is None else bg
    table = _fit_local_rule_3x3(pairs, bg)
    if table is None:
        return []
    keys = set()
    for r in range(len(query)):
        for c in range(len(query[0])):
            if query[r][c] != bg:
                continue
            k = _neighbourhood_3x3(query, r, c, bg)
            if k not in table:
                keys.add(k)
    seen = {query} | {x for x, _ in pairs}
    out: List[Grid] = []
    for k in sorted(keys):
        g = (tuple(k[0:3]), tuple(k[3:6]), tuple(k[6:9]))
        if g not in seen and g not in out:
            out.append(g)
    return out


def local_rule_ask_choice(pairs: Pairs, query: Grid,
                          bg: Optional[int] = None,
                          asked: Sequence[Grid] = ()) -> Optional[Grid]:
    """The first grid of :func:`local_rule_pool` that is not in ``asked``
    (the probes already asked), or ``None`` when none is left (Phase 496)."""
    seen = set(asked)
    for g in local_rule_pool(pairs, query, bg):
        if g not in seen:
            return g
    return None


def local_rule_ask_loop(pairs: Pairs, query: Grid,
                        oracle: Callable[[Grid], Optional[Grid]],
                        max_asks: int = 3) -> Dict[str, object]:
    """Solve with the shipped families plus the local-rule candidate, and
    while the verdict is ``unread`` because a ``local_rule_3x3`` survivor
    leaves 3x3 neighbourhoods unread on the query, ask the oracle for the
    first probe grid of :func:`local_rule_pool` not yet asked, add a grid
    reply as a new demonstration and read afresh, up to ``max_asks`` asks
    (Phase 496, ``COLOUR_INDUCTION_STUDY.md`` §19).

    A no-output reply keeps only the survivors that also give no output on
    the probe, as :func:`ask_loop` does.  The candidate is not in the
    shipped ``FITTED`` and this loop does not change :func:`ask_loop`."""
    fams = FITTED_LEGACY + (CANDIDATE_FITTED,)
    demos = list(pairs)
    reading = read_task(demos, query, fitted=fams)
    r = verdict(reading)
    asks: List[Dict[str, object]] = []
    asked: List[Grid] = []
    no_input = False
    while r["status"] == "unread" and len(asks) < max_asks:
        surv: List[Survivor] = reading["survivors"]   # type: ignore[assignment]
        cand = [s for s in surv
                if s.name == CANDIDATE_FITTED.name and s.unread]
        if not cand:
            break
        bg = int(reading["background"])             # type: ignore[arg-type]
        x = local_rule_ask_choice(demos, query, bg, asked)
        if x is None:
            no_input = True
            break
        asked.append(x)
        before = len(surv)
        y = oracle(x)
        if y is None:
            out = _outcome_fn(reading, demos, bg, fitted=fams)
            keep = [s for s in surv if out(s, x) is None]
            reading = dict(reading, survivors=keep)
            r = verdict(reading)
        else:
            demos = demos + [(x, y)]
            reading = read_task(demos, query, fitted=fams)
            r = verdict(reading)
        asks.append({"input": grid_text(x),
                     "reply": None if y is None else grid_text(y),
                     "reads": sum(len(s.unread) for s in cand),
                     "before": before,
                     "after": len(reading["survivors"]),  # type: ignore[arg-type]
                     "status": r["status"]})
    return {"status": r["status"], "answer": r.get("answer"),
            "asks": asks, "no_input": no_input,
            "survivors": [s.name for s in reading["survivors"]],
            "demonstrations": len(demos)}


def frame_probe_pool(pairs: Pairs, query: Grid,
                     bg: Optional[int] = None) -> List[Grid]:
    """The declared readable frame probes for the local-rule candidate
    ``local_rule_3x3`` (Phase 499, ``COLOUR_INDUCTION_STUDY.md`` §22).

    Frames in fixed order: height ``h`` in ``(3, 4, 5)``, width ``w`` in
    ``(3, 4, 5)``, border colour ``c`` in 1..9 with ``c != bg``; the grid is
    ``h`` by ``w`` of the background with a one-cell border of colour ``c``
    and the interior still background.  The query, a demonstration input and
    a repeat grid are skipped.  A frame is kept only when the candidate
    fitted on ``pairs`` can fully read it (no unread label from
    :func:`_apply_local_rule_3x3`).  The pool is empty when the candidate
    does not fit the demonstrations."""
    bg = background(pairs, query) if bg is None else bg
    table = _fit_local_rule_3x3(pairs, bg)
    if table is None:
        return []
    seen = {query} | {x for x, _ in pairs}
    out: List[Grid] = []
    for h in (3, 4, 5):
        for w in (3, 4, 5):
            for c in range(1, 10):
                if c == bg:
                    continue
                grid = [[bg] * w for _ in range(h)]
                for j in range(w):
                    grid[0][j] = c
                    grid[h - 1][j] = c
                for i in range(h):
                    grid[i][0] = c
                    grid[i][w - 1] = c
                g = tuple(tuple(row) for row in grid)
                if g in seen or g in out:
                    continue
                _pred, unread = _apply_local_rule_3x3(table, g, bg)
                if unread:
                    continue
                out.append(g)
    return out


def frame_ask_choice(pairs: Pairs, query: Grid,
                     reading: Optional[Dict[str, object]] = None,
                     bg: Optional[int] = None) -> Optional[Grid]:
    """The first frame of :func:`frame_probe_pool` on which the candidate
    survivor's reply differs from at least one other survivor's reply, or
    ``None`` when no candidate survivor is present or no frame splits it
    that way (Phase 499, ``COLOUR_INDUCTION_STUDY.md`` §22)."""
    fams = FITTED_LEGACY + (CANDIDATE_FITTED,)
    if reading is None:
        reading = read_task(pairs, query, fitted=fams)
    surv: List[Survivor] = reading["survivors"]   # type: ignore[assignment]
    if not any(s.name == CANDIDATE_FITTED.name for s in surv):
        return None
    bg = int(reading["background"]) if bg is None else bg  # type: ignore[arg-type]
    info = _outcome_info(reading, pairs, bg, fitted=fams)
    for g in frame_probe_pool(pairs, query, bg):
        reps = [info(s, g)[0] for s in surv]
        cand = [rep for s, rep in zip(surv, reps)
                if s.name == CANDIDATE_FITTED.name]
        if not cand:
            continue
        c_pred = cand[0]
        if any(rep != c_pred for s, rep in zip(surv, reps)
               if s.name != CANDIDATE_FITTED.name):
            return g
    return None


def frame_ask_loop(pairs: Pairs, query: Grid,
                   oracle: Callable[[Grid], Optional[Grid]],
                   max_asks: int = 3) -> Dict[str, object]:
    """Solve with the shipped families plus the local-rule candidate, and
    while the verdict is ``ambiguous`` and a ``local_rule_3x3`` survivor is
    present, ask the oracle for the chosen readable frame, add a grid reply
    as a new demonstration and read afresh, up to ``max_asks`` asks
    (Phase 499, ``COLOUR_INDUCTION_STUDY.md`` §22).

    A no-output reply keeps only the survivors that also give no output on
    the probe and adds no demonstration, as :func:`ask_loop` does.  The
    candidate is not in the shipped ``FITTED`` and this loop does not change
    :func:`ask_loop`."""
    fams = FITTED_LEGACY + (CANDIDATE_FITTED,)
    demos = list(pairs)
    reading = read_task(demos, query, fitted=fams)
    r = verdict(reading)
    asks: List[Dict[str, object]] = []
    no_input = False
    while r["status"] == "ambiguous" and len(asks) < max_asks:
        surv: List[Survivor] = reading["survivors"]   # type: ignore[assignment]
        if not any(s.name == CANDIDATE_FITTED.name for s in surv):
            break
        bg = int(reading["background"])             # type: ignore[arg-type]
        x = frame_ask_choice(demos, query, reading, bg)
        if x is None:
            no_input = True
            break
        before = len(surv)
        info = _outcome_info(reading, demos, bg, fitted=fams)
        c_pred = None
        for s in surv:
            if s.name == CANDIDATE_FITTED.name:
                c_pred = info(s, x)[0]
        y = oracle(x)
        if y is None:
            out = _outcome_fn(reading, demos, bg, fitted=fams)
            keep = [s for s in surv if out(s, x) is None]
            reading = dict(reading, survivors=keep)
            r = verdict(reading)
        else:
            demos = demos + [(x, y)]
            reading = read_task(demos, query, fitted=fams)
            r = verdict(reading)
        asks.append({"input": grid_text(x),
                     "candidate": None if c_pred is None else grid_text(c_pred),
                     "reply": None if y is None else grid_text(y),
                     "refutes": bool(y is not None and c_pred is not None
                                     and y != c_pred),
                     "before": before,
                     "after": len(reading["survivors"]),  # type: ignore[arg-type]
                     "status": r["status"]})
    return {"status": r["status"], "answer": r.get("answer"),
            "asks": asks, "no_input": no_input,
            "survivors": [s.name for s in reading["survivors"]],
            "demonstrations": len(demos)}


# ── the tool's text ────────────────────────────────────────────────────────

def _names(xs: Sequence[str], k: int = 4) -> str:
    return ", ".join(xs[:k]) + (f" and {len(xs) - k} more" if len(xs) > k
                                else "")


def induce_colour_text(pairs: Pairs, query: Grid
                       ) -> Tuple[bool, str, Dict[str, object]]:
    """``tool induce`` on a colour task: solve and say it in words."""
    reading = read_task(pairs, query)
    r = verdict(reading)
    inv = reading["invariants"]
    kept = [n for n, k in (("the colour counts", inv["counts_kept"]),
                           ("the colour set", inv["no_new_colour"]),
                           ("the shape", inv["shape_kept"])) if k]
    said = (f"background {r['background']}; every demonstration keeps "
            f"{', '.join(kept) if kept else 'none of colour counts, colour set and shape'}"
            f", so {r['skipped_by_invariant']} hypotheses were skipped by the "
            f"invariant reading (GLM.ColourInduction.count_perm) and "
            f"{r['tried']} tried")
    fig: Dict[str, object] = {
        "solver": "colour", "status": r["status"],
        "survivors": len(r["survivors"]), "background": r["background"],
        "skipped_by_invariant": r["skipped_by_invariant"],
        "tried": r["tried"], "demonstrations": len(pairs)}
    surv = r["survivors"]
    if r["status"] == "answered":
        fig["answer"] = grid_text(r["answer"])
        fig["tested"] = len(r["tested"])
        return True, (f"induce (colour): {grid_text(r['answer'])}, given by "
                      f"every one of the {len(surv)} hypotheses that fit all "
                      f"{len(pairs)} demonstrations ({_names(surv)}), "
                      f"{_names(r['tested'], 3)} tested; "
                      "GLM.ColourInduction.gate_sound makes it the true "
                      "rule's answer whenever the true rule is in the "
                      f"vocabulary [{said}]"), fig
    if r["status"] == "unread":
        need = "; ".join(f"{n} never read {', '.join(u)}"
                         for n, u in r["unread"].items())
        fig["unread"] = sorted(r["unread"])
        ask_sentence, choice = ask_text(pairs, query, reading)
        if choice is not None:
            fig["ask"] = grid_text(choice["input"])
            fig["ask_separates"] = choice["separates"]
        return False, (f"induce (colour): refused -- a fitted hypothesis that "
                       f"fits every demonstration needs, for this query, a "
                       f"parameter no demonstration showed ({need}) "
                       "(GLM.ColourInduction.unread_fitted_refuses); a "
                       f"demonstration showing it would decide; {ask_sentence} "
                       f"[{said}]"), fig
    if r["status"] == "ambiguous":
        fig["answers"] = r["answers"]
        ask_sentence, choice = ask_text(pairs, query, reading)
        if choice is not None:
            fig["ask"] = grid_text(choice["input"])
            fig["ask_separates"] = choice["separates"]
        return False, (f"induce (colour): refused -- the {len(surv)} "
                       f"hypotheses that fit every demonstration "
                       f"({_names(surv)}) disagree on the query, giving "
                       f"{len(r['answers'])} different answers; any answer "
                       "would be wrong for one of them; another "
                       f"demonstration would decide; {ask_sentence} [{said}]"), fig
    if r["status"] == "untested":
        fig["candidate"] = grid_text(r["candidate"])
        ask_sentence, choice = ask_text(pairs, query, reading)
        if choice is not None:
            fig["ask"] = grid_text(choice["input"])
            fig["ask_separates"] = choice["separates"]
        return False, (f"induce (colour): refused -- the hypotheses that fit "
                       f"({_names(surv)}) agree on "
                       f"{grid_text(r['candidate'])}, but each is a fitted "
                       "family none of whose fits was tested on a "
                       "demonstration it was not fitted to (the span rule, "
                       "GLM.ColourInduction.untested_never_answers); one "
                       f"more demonstration would test it; {ask_sentence} "
                       f"[{said}]"), fig
    if r["status"] == "undefined":
        return False, (f"induce (colour): refused -- the hypotheses that fit "
                       f"({_names(surv)}) give this query no output "
                       f"[{said}]"), fig
    return False, ("induce (colour): refused -- nothing in the vocabulary "
                   "(symmetries, gravity, crops, scaling, scaling by "
                   "distinct colours, single-colour bars, tiling, mirrors, "
                   "halves, symmetry completion, any two in turn, colour "
                   "maps, object recolouring, enclosed fill, half logic, "
                   f"row marker colours) fits every demonstration [{said}]"), fig


def induce_tool_text(arg: str) -> Tuple[bool, str, Dict[str, object]]:
    """The whole of ``tool induce``: a colour or shape-changing task goes to
    the colour solver; every other task to
    :func:`pipeline_kit.induce_text`, exactly as before Phase 178."""
    pairs, query, _err = parse_task(arg)
    if pairs is not None and query is not None and \
            is_colour_task(pairs, query):
        return induce_colour_text(pairs, query)
    from . import pipeline_kit as pk
    return pk.induce_text(arg)


# ── tool arc: the stored ARC tasks ─────────────────────────────────────────

def _arc_dir():
    from ..constants import source_material_item
    return source_material_item("arc_agi_17") / "data" / "training"


def arc_names() -> List[str]:
    """The stored ARC tasks, in name order."""
    d = _arc_dir()
    if not d.is_dir():
        return []
    return sorted(p.stem for p in d.glob("*.json"))


def arc_task_path(name: str):
    return _arc_dir() / f"{name.strip()}.json"


def arc_task(name: str) -> Optional[Dict[str, object]]:
    path = arc_task_path(name)
    if not name.strip() or not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def _g(rows) -> Grid:
    return tuple(tuple(int(v) for v in row) for row in rows)


def arc_solve(task: Dict[str, object]) -> Dict[str, object]:
    """Solve every test input of a stored task from its training pairs, and
    grade each answer against the stored output (used for grading only).
    ``status``: ``right`` (every test answered right), ``wrong`` (some test
    answered wrong), ``refused`` (otherwise)."""
    pairs = [(_g(p["input"]), _g(p["output"])) for p in task["train"]]
    tests = []
    for t in task["test"]:
        q = _g(t["input"])
        r = solve(pairs, q)
        want = _g(t["output"]) if "output" in t else None
        grade = ("refused" if r["status"] != "answered" else
                 "right" if r["answer"] == want else "wrong")
        tests.append({"status": r["status"], "grade": grade,
                      "survivors": len(r["survivors"]),
                      "answer": r.get("answer")})
    grades = [t["grade"] for t in tests]
    status = ("wrong" if "wrong" in grades else
              "right" if grades and all(g == "right" for g in grades) else
              "refused")
    return {"status": status, "tests": tests,
            "demonstrations": len(pairs)}


def arc_text(name: str) -> Tuple[bool, str, Dict[str, object]]:
    """``tool arc NAME``: the stored task solved from its training pairs,
    every test answer graded against the stored output."""
    name = name.strip()
    task = arc_task(name)
    if task is None:
        known = arc_names()
        return False, (f"arc: refused -- no stored ARC task named {name!r}"
                       + (f"; the {len(known)} stored tasks include "
                          f"{', '.join(known[:5])}" if known else
                          "; no ARC tasks are stored")), \
            {"status": "unknown", "task": name}
    r = arc_solve(task)
    fig: Dict[str, object] = {
        "status": r["status"], "task": name,
        "tests": len(r["tests"]),
        "answered": sum(t["grade"] != "refused" for t in r["tests"]),
        "right": sum(t["grade"] == "right" for t in r["tests"]),
        "wrong": sum(t["grade"] == "wrong" for t in r["tests"])}
    parts = []
    for i, t in enumerate(r["tests"], 1):
        if t["grade"] == "refused":
            parts.append(f"test {i}: refused ({t['status']}, "
                         f"{t['survivors']} survivors)")
        else:
            parts.append(f"test {i}: {grid_text(t['answer'])} -- "
                         f"{t['grade'].upper()}")
    head = {"right": "RIGHT", "wrong": "WRONG",
            "refused": "refused"}[r["status"]]
    return r["status"] == "right", (
        f"arc {name}: {head} from {r['demonstrations']} training pairs by "
        f"the colour solver of tool induce; {'; '.join(parts)} (each answer "
        "graded against the stored output)"), fig
