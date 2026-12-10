"""``glm_universal.reasoning.vision_faculties`` -- the three faculties, ported.

Ported from ``glm_vision_experiments_v14`` (``source_material/ToDo``), whose
directive was the owner's own sentence: *"when everything is an option a filter
helps us cut out options, understanding helps us build a picture to test,
cross-domain helps us check."*

``filter``
    **Look before you verify.**  A candidate rule is applied to a training input
    and the result is compared with what the training *outputs* look like, on
    eight dimensions: palette, size, structure, aspect, connected components,
    symmetry, density, colour count.  A candidate that fails any of them is cut
    before it is ever checked against the pairs, which is the cheap gate.
``understand``
    **Build a picture to test.**  The generators read the pairs and propose the
    rules that could explain them: identity, a consistent recolour, and the
    geometric family (the dihedral group, the four gravities, scale, crop).
``cross_domain``
    **Check across modalities.**  Every operation has words, and the words parse
    back to the operation.  A rule the machine cannot say is a rule it cannot
    check against language, so the round trip is the check.

Two differences from the item, both recorded rather than hidden: the item's
``density`` and ``aspect`` tests use floats, and this port uses :class:`Fraction`
with a tolerance of ``1/5`` (D7 -- no float on a result path); and the item's
``RichFeedback`` carries nine flags of which only eight are in ``passes``, so
this port keeps the eight that decide and drops the ninth rather than let a flag
that never votes look like a vote.

Nothing is stored: every candidate is generated from the pairs it is given.

What this port leaves out
-------------------------
Two parts of the item are **not** here, and the record says so too, so the claim
matches the code:

``PhysicalCostLayer`` and ``CostVector``
    The item's cost layer: Landauer's bound per bit, a CMOS energy per operation,
    and a vector counting multiplications, additions, subtractions, XORs,
    modular inverses and comparisons.  It is left out because nothing in this
    package reads a cost yet -- there is no budget to spend and no planner that
    would choose a cheaper rule -- so porting it would add a number no result
    depends on.  It is also the one part of the item that would need its own
    exactness review: the item's ``landauer_per_bit`` sums a truncated series for
    ``ln 2``, and a truncated series is a bound, not a value.
``conditional_recolour``
    The item's rule that recolours a connected component by its **size bucket**
    (1, 2-3, 4-7, 8-15, 16+).  It is left out because the buckets are the item's
    own choice, not a fact about the pairs, and a rule that only works at those
    cut points would look like understanding when it is a lookup.  The port keeps
    the plain recolour, which is forced by the pairs, and leaves the bucketed one
    for a round that declares its buckets before it measures.

So the three faculties here are the item's three faculties **minus** its cost
layer and its bucketed recolour.  A reader who wants the whole item should read
it at ``source_material/ToDo/glm_vision_experiments_v14.py``, which stays byte
as supplied.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from typing import Callable, Dict, Iterable, List, Mapping, Sequence, Tuple

__all__ = [
    "Grid", "Candidate", "Look", "OPERATIONS", "WORDS", "DENSITY_TOLERANCE",
    "look", "understand", "verify", "filter_candidates", "words_for",
    "words_to_operation", "round_trip", "report",
]

#: A grid is rows of colour numbers, as tuples so a rule cannot alter its input.
Grid = Tuple[Tuple[int, ...], ...]

#: How near two densities must be to count as the same look (the item used 0.2).
DENSITY_TOLERANCE = Fraction(1, 5)


# ---------------------------------------------------------------------------
# the operations the machine can name
# ---------------------------------------------------------------------------

def _identity(g: Grid) -> Grid:
    return tuple(tuple(row) for row in g)


def _rotate_90(g: Grid) -> Grid:
    return tuple(tuple(row) for row in zip(*g[::-1]))


def _rotate_180(g: Grid) -> Grid:
    return tuple(tuple(row) for row in (r[::-1] for r in g[::-1]))


def _rotate_270(g: Grid) -> Grid:
    return tuple(tuple(row) for row in zip(*g))[::-1]


def _flip_h(g: Grid) -> Grid:
    return tuple(tuple(row) for row in (r[::-1] for r in g))


def _flip_v(g: Grid) -> Grid:
    return tuple(tuple(row) for row in g[::-1])


def _transpose(g: Grid) -> Grid:
    return tuple(tuple(row) for row in zip(*g))


def _gravity_down(g: Grid) -> Grid:
    h, w = len(g), len(g[0]) if g else 0
    out = [[0] * w for _ in range(h)]
    for x in range(w):
        cells = [g[y][x] for y in range(h) if g[y][x] != 0]
        for i, c in enumerate(cells):
            out[h - len(cells) + i][x] = c
    return tuple(tuple(row) for row in out)


def _gravity_up(g: Grid) -> Grid:
    h, w = len(g), len(g[0]) if g else 0
    out = [[0] * w for _ in range(h)]
    for x in range(w):
        cells = [g[y][x] for y in range(h) if g[y][x] != 0]
        for i, c in enumerate(cells):
            out[i][x] = c
    return tuple(tuple(row) for row in out)


def _gravity_left(g: Grid) -> Grid:
    h, w = len(g), len(g[0]) if g else 0
    out = [[0] * w for _ in range(h)]
    for y in range(h):
        cells = [c for c in g[y] if c != 0]
        for i, c in enumerate(cells):
            out[y][i] = c
    return tuple(tuple(row) for row in out)


def _gravity_right(g: Grid) -> Grid:
    h, w = len(g), len(g[0]) if g else 0
    out = [[0] * w for _ in range(h)]
    for y in range(h):
        cells = [c for c in g[y] if c != 0]
        for i, c in enumerate(cells):
            out[y][w - len(cells) + i] = c
    return tuple(tuple(row) for row in out)


def _scale_2(g: Grid) -> Grid:
    out: List[Tuple[int, ...]] = []
    for row in g:
        doubled = tuple(c for c in row for _ in range(2))
        out.extend([doubled, doubled])
    return tuple(out)


def _crop_bbox(g: Grid) -> Grid:
    if not g or not g[0]:
        return g
    h, w = len(g), len(g[0])
    rows = [y for y in range(h) if any(g[y][x] != 0 for x in range(w))]
    cols = [x for x in range(w) if any(g[y][x] != 0 for y in range(h))]
    if not rows or not cols:
        return ((0,),)
    return tuple(tuple(g[y][x] for x in range(cols[0], cols[-1] + 1))
                 for y in range(rows[0], rows[-1] + 1))


#: Every operation the machine can name, with the code that does it.
OPERATIONS: Mapping[str, Callable[[Grid], Grid]] = {
    "identity": _identity,
    "rotate_90": _rotate_90,
    "rotate_180": _rotate_180,
    "rotate_270": _rotate_270,
    "flip_horizontal": _flip_h,
    "flip_vertical": _flip_v,
    "transpose": _transpose,
    "gravity_down": _gravity_down,
    "gravity_up": _gravity_up,
    "gravity_left": _gravity_left,
    "gravity_right": _gravity_right,
    "scale_2x": _scale_2,
    "crop_bbox": _crop_bbox,
}

#: The words for each operation -- the language side of the cross-domain check.
WORDS: Mapping[str, str] = {
    "identity": "the grid stays the same",
    "rotate_90": "rotate 90 degrees clockwise",
    "rotate_180": "rotate 180 degrees",
    "rotate_270": "rotate 90 degrees counterclockwise",
    "flip_horizontal": "flip left to right",
    "flip_vertical": "flip top to bottom",
    "transpose": "flip along the main diagonal",
    "gravity_down": "nonzero cells fall down",
    "gravity_up": "nonzero cells float up",
    "gravity_left": "nonzero cells slide left",
    "gravity_right": "nonzero cells slide right",
    "scale_2x": "scale by 2, each cell becomes 2 by 2",
    "crop_bbox": "crop to the bounding box of nonzero cells",
}


# ---------------------------------------------------------------------------
# the filter: eight dimensions of looking
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Look:
    """What a candidate's output looks like, against what the outputs look like."""

    palette: bool
    size: bool
    structure: bool
    aspect: bool
    components: bool
    symmetry: bool
    density: bool
    colours: bool
    reasons: Tuple[str, ...] = ()

    @property
    def passes(self) -> bool:
        return all((self.palette, self.size, self.structure, self.aspect,
                    self.components, self.symmetry, self.density, self.colours))

    @property
    def n_passes(self) -> int:
        return sum((self.palette, self.size, self.structure, self.aspect,
                    self.components, self.symmetry, self.density, self.colours))

    def summary(self) -> str:
        flags = ("palette", "size", "structure", "aspect", "components",
                 "symmetry", "density", "colours")
        shown = " ".join(f"{name}={'ok' if getattr(self, name) else 'no'}" for name in flags)
        return f"{shown} | {self.n_passes}/8"


def _colours(grid: Grid) -> set:
    return {c for row in grid for c in row}


def _components(grid: Grid) -> int:
    """Connected components of equal colour, four-neighbour."""
    if not grid or not grid[0]:
        return 0
    h, w = len(grid), len(grid[0])
    seen = [[False] * w for _ in range(h)]
    count = 0
    for sy in range(h):
        for sx in range(w):
            if seen[sy][sx]:
                continue
            count += 1
            colour = grid[sy][sx]
            stack = [(sy, sx)]
            seen[sy][sx] = True
            while stack:
                y, x = stack.pop()
                for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    ny, nx = y + dy, x + dx
                    if (0 <= ny < h and 0 <= nx < w and not seen[ny][nx]
                            and grid[ny][nx] == colour):
                        seen[ny][nx] = True
                        stack.append((ny, nx))
    return count


def _symmetries(grid: Grid) -> frozenset:
    found = set()
    if grid and all(row == row[::-1] for row in grid):
        found.add("h")
    if grid == grid[::-1]:
        found.add("v")
    return frozenset(found)


def _density(grid: Grid) -> Fraction:
    total = len(grid) * (len(grid[0]) if grid else 0)
    if total == 0:
        return Fraction(0)
    return Fraction(sum(1 for row in grid for c in row if c != 0), total)


def _aspect(grid: Grid) -> Fraction:
    if not grid or not grid[0]:
        return Fraction(0)
    return Fraction(len(grid), len(grid[0]))


def look(candidate: Callable[[Grid], Grid], pairs: Sequence[Tuple[Grid, Grid]]) -> Look:
    """Apply the candidate to the first training input and look at the result."""
    if not pairs:
        return Look(False, False, False, False, False, False, False, False, ("no pairs",))
    try:
        sample = candidate(pairs[0][0])
    except Exception as exc:                       # a candidate that cannot run is cut
        return Look(False, False, False, False, False, False, False, False,
                    (f"{type(exc).__name__}: {exc}",))
    outputs = [out for _, out in pairs]
    out_colours = set().union(*(_colours(o) for o in outputs))
    out_sizes = {(len(o), len(o[0]) if o else 0) for o in outputs}
    out_aspects = {_aspect(o) for o in outputs}
    out_components = {_components(o) for o in outputs}
    out_symmetries = set().union(*(_symmetries(o) for o in outputs))
    out_densities = {_density(o) for o in outputs}
    out_colour_counts = {len(_colours(o)) for o in outputs}

    sample_colours = _colours(sample)
    reasons: List[str] = []
    palette = sample_colours <= out_colours
    if not palette:
        reasons.append("palette")
    size = (len(sample), len(sample[0]) if sample else 0) in out_sizes
    if not size:
        reasons.append("size")
    structure = len(sample_colours) >= 2 or (len(sample) * (len(sample[0]) if sample else 0)) <= 1
    if not structure:
        reasons.append("structure")
    aspect = _aspect(sample) in out_aspects
    if not aspect:
        reasons.append("aspect")
    components = _components(sample) in out_components
    if not components:
        reasons.append("components")
    symmetry = _symmetries(sample) <= out_symmetries
    if not symmetry:
        reasons.append("symmetry")
    density = any(abs(_density(sample) - d) <= DENSITY_TOLERANCE for d in out_densities)
    if not density:
        reasons.append("density")
    colours = len(sample_colours) in out_colour_counts
    if not colours:
        reasons.append("colours")
    return Look(palette, size, structure, aspect, components, symmetry, density, colours,
                tuple(reasons))


# ---------------------------------------------------------------------------
# understanding: build a picture to test
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Candidate:
    """One rule the pairs could be explained by."""

    name: str
    apply: Callable[[Grid], Grid]
    witness: str = ""

    def __call__(self, grid: Grid) -> Grid:
        return self.apply(grid)


def _recolour_map(pairs: Sequence[Tuple[Grid, Grid]]) -> Dict[int, int]:
    """The colour map the pairs force, or an empty map if they force none."""
    mapping: Dict[int, int] = {}
    for inp, out in pairs:
        if len(inp) != len(out) or (inp and len(inp[0]) != len(out[0])):
            return {}
        for y in range(len(inp)):
            for x in range(len(inp[0])):
                src, dst = inp[y][x], out[y][x]
                if mapping.get(src, dst) != dst:
                    return {}
                mapping[src] = dst
    return mapping


def understand(pairs: Sequence[Tuple[Grid, Grid]]) -> Tuple[Candidate, ...]:
    """The rules the pairs suggest, before any of them is verified."""
    built: List[Candidate] = []
    if pairs and all(inp == out for inp, out in pairs):
        built.append(Candidate("identity", _identity, "every pair is unchanged"))
    mapping = _recolour_map(pairs)
    if mapping and any(src != dst for src, dst in mapping.items()):
        table = dict(mapping)
        built.append(Candidate(
            "recolour",
            lambda g, m=table: tuple(tuple(m.get(c, c) for c in row) for row in g),
            f"colour map {sorted(table.items())}"))
    for name, fn in OPERATIONS.items():
        if name == "identity":
            continue
        built.append(Candidate(name, fn, WORDS[name]))
    return tuple(built)


def verify(candidate: Candidate, pairs: Sequence[Tuple[Grid, Grid]]) -> bool:
    """The candidate must reproduce every training output, or it is not a rule."""
    for inp, out in pairs:
        try:
            if candidate(inp) != out:
                return False
        except Exception:
            return False
    return True


def filter_candidates(pairs: Sequence[Tuple[Grid, Grid]]
                      ) -> Tuple[Tuple[Tuple[Candidate, Look], ...], Tuple[Tuple[Candidate, Look], ...]]:
    """Look at every candidate first; return ``(kept, cut)``."""
    kept: List[Tuple[Candidate, Look]] = []
    cut: List[Tuple[Candidate, Look]] = []
    for candidate in understand(pairs):
        seen = look(candidate, pairs)
        (kept if seen.passes else cut).append((candidate, seen))
    return tuple(kept), tuple(cut)


# ---------------------------------------------------------------------------
# cross-domain: the words and the operation must agree
# ---------------------------------------------------------------------------

def words_for(name: str) -> str:
    return WORDS.get(name, "")


def words_to_operation(text: str) -> str:
    """The operation a phrase names, or the empty string."""
    wanted = text.strip().lower()
    if not wanted:
        return ""
    for name, words in WORDS.items():
        if words == wanted:
            return name
    for name, words in WORDS.items():
        if wanted in words:
            return name
    return ""


def round_trip() -> Tuple[str, ...]:
    """The operations whose words parse back to themselves."""
    return tuple(name for name in OPERATIONS if words_to_operation(WORDS[name]) == name)


# ---------------------------------------------------------------------------
# what each faculty gives
# ---------------------------------------------------------------------------

#: A puzzle the three faculties can be shown: a 90-degree turn, twice.
PUZZLE: Tuple[Tuple[Grid, Grid], ...] = (
    (((1, 2), (3, 4)), ((3, 1), (4, 2))),
    (((5, 6), (7, 8)), ((7, 5), (8, 6))),
)


def report() -> str:
    """The three faculties on one puzzle, with the figure each one gives."""
    pairs = PUZZLE
    proposed = understand(pairs)
    kept, cut = filter_candidates(pairs)
    verified = tuple(c for c, _ in kept if verify(c, pairs))
    lines = ["the three faculties on one puzzle (a quarter turn)"]
    lines.append(f"  understand   {len(proposed)} candidate(s) built: "
                 f"{', '.join(c.name for c in proposed[:4])}"
                 f"{' ...' if len(proposed) > 4 else ''}")
    lines.append(f"  filter       {len(kept)} kept, {len(cut)} cut before verification"
                 f" (cut: {', '.join(c.name for c, _ in cut[:4])}"
                 f"{' ...' if len(cut) > 4 else ''})")
    lines.append(f"  verify       {len(verified)} of {len(kept)} kept candidate(s) reproduce every pair: "
                 f"{', '.join(c.name for c in verified) or 'none'}")
    lines.append(f"  cross-domain {len(WORDS)} operation(s) have words, "
                 f"{len(round_trip())} of {len(OPERATIONS)} parse back to themselves")
    return "\n".join(lines)
