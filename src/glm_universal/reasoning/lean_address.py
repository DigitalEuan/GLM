"""``glm_universal.reasoning.lean_address`` -- Leech addresses for Lean declarations.

The question this module answers
--------------------------------
The formal development under ``RequestProject/GLM/`` has grown to hundreds of
declarations.  Can each one be given a **deterministic Leech address**, so that
the machine can hold a Lean result the same way it holds a physical quantity --
as a point of the 24-dimensional lattice -- and so that "nearby address" means
something?

The answer this module measures is: **yes to determinism, partly to meaning,
and the two are not the same thing.**  An address is a *resolution*, exactly in
the sense of :mod:`glm_universal.reasoning.dimension_layers` and
``RequestProject/GLM/Layers.lean``: it shows whatever its coordinates carry and
conflates everything else.  So the honest report is not "the address means the
declaration" but three measured numbers --

* how many declarations get **distinct** addresses (injectivity),
* how often the feature vector is **read back exactly** from the address
  (round-trip fidelity, i.e. how much the quantiser costs), and
* whether address distance **tracks** anything a reader would call related
  (measured against two null models, not against intuition).

Nothing here is a float.  Coordinates are integers, distances are integers
(squared Euclidean), and rates are exact :class:`~fractions.Fraction`.

How an address is built
-----------------------
Three schemes are computed for every declaration, so that the interesting one
can be scored against controls:

``feature``
    The structural scheme.  A declaration is reduced to the 24 integer counts
    listed in :data:`FEATURE_NAMES` -- how many quantifiers, implications,
    equalities, order relations, big operators; which carrier types it names;
    how long the statement is; how many other declarations of the development
    it cites and how many cite it; how deep its namespace is; what kind of
    declaration it is.  The vector is multiplied by :data:`SCALE` and sent to
    its **nearest Leech point** by the exact decoder in
    :func:`glm_universal.reasoning.analogy.nearest_lattice_point`.  Note what
    is *not* in the vector: the name, the file, the namespace string.  So
    "declarations from one file land near each other" is a prediction the
    scheme can fail, not something built into it.

``hash_control``
    **A control, not an addressing scheme.**  SHA-256 of the fully qualified
    name, twenty four bytes of it reduced to the same coordinate range,
    decoded to the nearest Leech point.  Perfectly deterministic and perfectly
    stable -- and by construction it knows nothing whatever about the
    declaration.  It is computed here for one purpose: to show, in the same
    table and on the same statistics, what an address looks like when it
    carries no information about its subject.  Nothing in the package ever
    addresses anything by digest.  The standing rule, recorded as directive D3
    of ``PROJECT_DIRECTIVES.md``, is: *a digest addresses integrity, never
    meaning; anything that must mean something encodes recoverable information
    about its subject.*

``shuffled``
    The null model that controls for the geometry itself.  It is the multiset
    of ``feature`` addresses re-assigned to declarations by a seeded
    permutation, so it has exactly the same distances available to it and only
    the pairing is destroyed.  Any separation ``feature`` shows over
    ``shuffled`` is separation the features supplied.

Speaking Lean back
------------------
:func:`describe_address` inverts the quantiser: divide by :data:`SCALE`, round
to the nearest integer, and read the coordinates off as the sentence they came
from ("a universally quantified equality over Fin, cited by 4 results").  It
succeeds exactly when the quantisation error stayed below half a scale unit in
every coordinate, and :func:`round_trip_report` counts how often that happens.
That count *is* the fidelity of the claim "the address means the declaration".

The cache, and why it is hash-guarded
-------------------------------------
One nearest-point decode costs about a tenth of a second, and the development
has hundreds of declarations, so the addresses are computed once and stored in
``reasoning/_data/lean_addresses.json`` next to the SHA-256 digest of the Lean
tree they were computed from (:func:`glm_universal.signoff.ledger.tree_digest`).
Every read re-computes that digest.  If a single byte of a single ``.lean``
file changes, the digest changes, and the report says ``stale`` instead of
quietly answering from a cache that no longer describes the sources.  That is
the sign-off discipline of :mod:`glm_universal.signoff` applied to a derived
artefact: *unchanged input plus recorded digest is a licence to reuse; anything
else is recomputed.*

Regenerate with::

    python -m glm_universal.tools lean-address --write

What is proved, and where
-------------------------
``RequestProject/GLM/Address.lean`` carries the part that is a theorem rather
than a measurement: a quantiser onto any subset of a metric space moves a point
by at most the covering radius, so addresses of nearby declarations are nearby
(``GLM.Address.Quantiser.dist_le``); two declarations further apart than
twice the covering radius cannot share an address
(``GLM.Address.Quantiser.ne_of_far``); and -- the part that matters for
"meaning" -- equal features force equal addresses
(``GLM.Address.address_congr``), so the address can carry no distinction the
feature map has already thrown away.  The conflation classes of that map are
exactly the boundary of a layer in the sense of ``Layers.lean``.
"""

from __future__ import annotations

import json
import re
import sys
from array import array
from operator import mul as _mul, sub as _sub
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from ..derived import memo
from .. import integrity
from . import analogy
from . import llvq_table
from . import lean_book as _lb

# ===========================================================================
#  Locating the Lean development
# ===========================================================================

_HERE = Path(__file__).resolve()

#: Where the Lean sources live, relative to this file: the single copy,
#: ``glm_lean/RequestProject/GLM``, which ``lake build`` compiles.
DATA_PATH = _HERE.parent / "_data" / "lean_addresses.json"

#: Schema 2 adds the namespace and the head of the statement to each row of
#: ``declarations``, so a reader that answers *about* a declaration -- the
#: runtime's field surface -- can answer from the stored book instead of
#: parsing the development.  See :mod:`glm_universal.reasoning.lean_book`.
SCHEMA = 2

#: How much of a statement the book keeps.  The field surface shows the head
#: of a statement rather than the whole of it, and the book stores exactly
#: what the surface shows: storing more would be storing what nothing reads.
STATEMENT_CHARS = 200


def lean_root() -> Optional[Path]:
    """The directory holding the Lean development, or ``None``."""
    import importlib
    _lt = importlib.import_module("glm_universal.reasoning.lean_tree")
    return _lt.lean_root()


def lean_available() -> bool:
    """Whether the Lean development is present (optional check)."""
    import importlib
    _lt = importlib.import_module("glm_universal.reasoning.lean_tree")
    return _lt.lean_available()


def lean_file_for(name: str, create: bool = False):
    """The Lean file a declaration lives in (or would), plus present flag."""
    import importlib
    _lt = importlib.import_module("glm_universal.reasoning.lean_tree")
    return _lt.lean_file_for(name, create=create)


def source_label() -> str:
    """``lean`` when the development is present, else ``python``."""
    import importlib
    _lt = importlib.import_module("glm_universal.reasoning.lean_tree")
    return _lt.source_label()


def lean_files() -> Tuple[Path, ...]:
    """Every ``.lean`` file of the development, in a stable order."""
    import importlib
    _lt = importlib.import_module("glm_universal.reasoning.lean_tree")
    return _lt.lean_files()


def tree_digest() -> str:
    """SHA-256 over the Lean sources: name and content of every file."""
    import importlib
    _lt = importlib.import_module("glm_universal.reasoning.lean_tree")
    return _lt.tree_digest()


# ===========================================================================
#  Parsing the sources
# ===========================================================================

_DECL = re.compile(
    r"^(?:@\[[^\]]*\]\s*)?"
    r"(?:(?:public|private|protected|noncomputable|partial|unsafe|scoped)\s+)*"
    r"(theorem|lemma|def|abbrev|structure|inductive|instance|example)\b"
    r"(?:\s+([^\s:({\[\]]+))?")

_NAMESPACE = re.compile(r"^namespace\s+(\S+)")
_END = re.compile(r"^end\s*(\S*)")

#: Which integer goes in the ``kind`` coordinate.
KIND_CODE = {
    "theorem": 1,
    "lemma": 1,
    "def": 2,
    "abbrev": 2,
    "structure": 3,
    "inductive": 3,
    "instance": 4,
    "example": 5,
}


@dataclass(frozen=True)
class Declaration:
    """One top-level declaration of the Lean development."""

    name: str            # fully qualified, e.g. GLM.Info.Layer.Visible.mono
    kind: str            # theorem | lemma | def | abbrev | structure | ...
    file: str            # path relative to the development root
    line: int            # 1-based line of the declaration keyword
    namespace: str       # the enclosing namespace, possibly ""
    statement: str       # the text between the name and the first ':=' 
    body: str            # everything after that

    @property
    def short(self) -> str:
        """The name without its namespace."""
        return self.name.rsplit(".", 1)[-1] if "." in self.name else self.name


def _split_statement(text: str) -> Tuple[str, str]:
    """Statement and body: everything up to the first top-level ``:=``."""
    depth = 0
    i = 0
    while i < len(text) - 1:
        ch = text[i]
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif depth == 0 and ch == ":" and text[i + 1] == "=":
            return text[:i], text[i + 2:]
        i += 1
    return text, ""


def _comment_depth_after(line: str, depth: int) -> int:
    """Block-comment nesting depth at the end of ``line``.

    Lean's block comments ``/- ... -/`` nest, and a documentation comment
    ``/-- ... -/`` is one of them.  A line comment ``--`` outside a block runs
    to the end of the line and cannot open one.
    """
    i = 0
    while i < len(line):
        if depth == 0 and line.startswith("--", i):
            break
        if line.startswith("/-", i):
            depth += 1
            i += 2
            continue
        if depth > 0 and line.startswith("-/", i):
            depth -= 1
            i += 2
            continue
        i += 1
    return depth


def parse_file(path: Path, relative_to: Optional[Path] = None
               ) -> Tuple[Declaration, ...]:
    """Every top-level declaration of one Lean file, in source order.

    A line-based reader, not a Lean parser: a declaration is a line beginning
    at column zero with one of the declaration keywords, and it runs to the
    next such line, the next ``namespace`` or the matching ``end``.  The Lean
    development this package ships is written in exactly that style, and
    :func:`parser_agreement` measures the agreement against the compiler's own
    list rather than assuming it.
    """
    rel = str(path.relative_to(relative_to)) if relative_to else path.name
    lines = path.read_text(encoding="utf-8").splitlines()
    stack: List[str] = []
    out: List[Declaration] = []
    pending: Optional[Tuple[str, str, int, List[str], str]] = None

    def flush() -> None:
        nonlocal pending
        if pending is None:
            return
        kind, name, line, text, ns = pending
        statement, body = _split_statement("\n".join(text))
        out.append(Declaration(name=name, kind=kind, file=rel, line=line,
                               namespace=ns, statement=statement, body=body))
        pending = None

    depth = 0
    for number, line in enumerate(lines, 1):
        in_comment = depth > 0
        depth = _comment_depth_after(line, depth)
        if in_comment:
            # Inside a block comment nothing is a declaration; the text still
            # belongs to whatever declaration is open, if any.
            if pending is not None:
                pending[3].append(line)
            continue
        match = _DECL.match(line)
        if match:
            flush()
            short = match.group(2) or f"_example_{number}"
            ns = ".".join(stack)
            full = f"{ns}.{short}" if ns else short
            pending = (match.group(1), full, number, [line], ns)
            continue
        if line.startswith("namespace "):
            flush()
            stack.append(_NAMESPACE.match(line).group(1))
            continue
        if line.startswith("end"):
            closing = _END.match(line)
            if closing and stack and closing.group(1) == stack[-1]:
                flush()
                stack.pop()
                continue
        if pending is not None:
            pending[3].append(line)
    flush()
    return tuple(out)


_declaration_cache: Optional[Tuple[Declaration, ...]] = None


def declarations(refresh: bool = False) -> Tuple[Declaration, ...]:
    """Every declaration of the development, ordered by file then line."""
    global _declaration_cache
    if _declaration_cache is not None and not refresh:
        return _declaration_cache
    root = lean_root()
    if root is None:
        _declaration_cache = ()
        return _declaration_cache
    out: List[Declaration] = []
    for path in lean_files():
        out.extend(parse_file(path, relative_to=root))
    _declaration_cache = tuple(out)
    return _declaration_cache


def declaration(name: str) -> Optional[Declaration]:
    """Look a declaration up by full name, or by short name if unambiguous."""
    table = {d.name: d for d in declarations()}
    if name in table:
        return table[name]
    hits = [d for d in declarations() if d.short == name or d.name.endswith("." + name)]
    if len(hits) == 1:
        return hits[0]
    return None


# ===========================================================================
#  The feature map
# ===========================================================================

#: The 24 coordinates, in order.  Each is a small non-negative integer, capped
#: at :data:`CAP` so that no single declaration can dominate the geometry.
FEATURE_NAMES: Tuple[str, ...] = (
    "forall", "exists", "implication", "iff", "conjunction", "disjunction",
    "negation", "equality", "order", "divisibility", "big_operator",
    "numeral", "binder", "nat", "int", "rat_real", "fin", "collection",
    "prop_bool", "statement_size", "cites", "cited_by", "namespace_depth",
    "kind",
)

assert len(FEATURE_NAMES) == 24

#: No coordinate exceeds this before scaling.
CAP = 12

#: The feature vector is multiplied by this before being decoded.  Nine, and
#: not the obvious eight, for two measured reasons that :func:`scale_sweep`
#: reproduces:
#:
#: * **Lossless.**  The covering radius of the lattice in this integer model is
#:   :data:`COVERING_RADIUS` ``= 4``, so quantising moves no coordinate by more
#:   than 4; any scale of 8 or more therefore keeps every coordinate inside
#:   half a step and the feature vector is recovered exactly.  Below that it is
#:   not: at scale 4 the default :func:`scale_sweep` sample loses about half
#:   of its declarations on the way back.
#: * **Not degenerate.**  ``8 Z^24`` is *contained* in the lattice, so at scale
#:   8 every scaled feature vector is already a lattice point and the decoder
#:   does nothing at all -- the "Leech address" would be a relabelled cube.  At
#:   scale 9 every point moves, so the address really is a lattice point chosen
#:   by the decoder, in the same space and the same metric as the package's
#:   physical carriers.
#:
#: Nine is the smallest scale that is both.
SCALE = 9

_TOKEN = re.compile(r"[A-Za-z_][A-Za-z0-9_.'!?]*")
_NUMERAL = re.compile(r"(?<![A-Za-z0-9_])\d+")


def _count(text: str, *needles: str) -> int:
    return sum(text.count(n) for n in needles)


#: The type vocabulary the six carrier coordinates read (Phase 101).
TYPE_WORDS: Tuple[str, ...] = ("Nat", "Int", "Rat", "Real", "Fin", "Finset",
                               "Set", "List", "Multiset", "Prop", "Bool",
                               "Decidable")

#: An identifier, split at dots: exactly the tokens the anonymous register
#: renames (``reasoning/anonymous.py``), so a type word is counted only where
#: a renaming that keeps the type vocabulary would keep it too.
_WORD = re.compile(r"[A-Za-z_][A-Za-z0-9_']*")


def type_words(text: str) -> Dict[str, int]:
    """How often each type word occurs as a *whole* identifier of ``text``.

    Up to Phase 100 the carrier coordinates counted the word wherever it
    occurred, so ``natCast`` or ``IntervalSet`` added to a type count and a
    declaration whose *name* spelled a type lost the count when the name was
    renamed -- item 5 of ``STATUS.md`` §3.4, the leak in the feature map.
    ``Nat.succ`` still counts ``Nat``: a type's namespace is type vocabulary.
    """
    counts = {word: 0 for word in TYPE_WORDS}
    for token in _WORD.findall(text):
        if token in counts:
            counts[token] += 1
    return counts


def _statement_equalities(text: str) -> int:
    """``=`` signs that are genuine equalities, not part of another token."""
    total = 0
    for i, ch in enumerate(text):
        if ch != "=":
            continue
        before = text[i - 1] if i else " "
        after = text[i + 1] if i + 1 < len(text) else " "
        if before in ":=<>!≤≥" or after in "=>":
            continue
        total += 1
    return total


def _cited_names(decl: Declaration, index: Mapping[str, str]) -> frozenset:
    """Which other declarations of the development this one names.

    ``index`` maps every short name and every full name to a full name.  A
    token counts as a citation when it resolves through that index to a
    declaration other than this one.
    """
    text = decl.statement + "\n" + decl.body
    found = set()
    for token in _TOKEN.findall(text):
        target = index.get(token)
        if target is None and "." in token:
            target = index.get(token.rsplit(".", 1)[-1])
        if target is not None and target != decl.name:
            found.add(target)
    return frozenset(found)


def citation_index() -> Dict[str, str]:
    """Short and full names to full names; ambiguous short names are dropped."""
    full = {d.name for d in declarations()}
    short_counts: Dict[str, int] = {}
    for d in declarations():
        short_counts[d.short] = short_counts.get(d.short, 0) + 1
    index: Dict[str, str] = {name: name for name in full}
    for d in declarations():
        if short_counts[d.short] == 1:
            index.setdefault(d.short, d.name)
        # the namespace-qualified tail is unambiguous when the full name is
        tail = d.name.split(".")
        if len(tail) >= 2:
            index.setdefault(".".join(tail[-2:]), d.name)
    return index


@memo
def legacy_citation_graph() -> Dict[str, frozenset]:
    """The citation graph as it was read up to Phase 100 -- kept as the record.

    Every identifier token of the statement and body, comments included, is
    looked up by its full name, its namespace-qualified tail, or -- when that
    fails -- by its *unique short name anywhere in the development*, and a dotted
    token falls back to its last component.  That last-resort lookup is the
    leak Phase 100 found (``studies/CORPUS_RESAMPLE_STUDY.md`` §4.4): a bound
    variable ``a`` resolves to ``GLM.Heisenberg.a``, ``Nat.zero`` to
    ``GLM.PCGS.Cost.zero``, a word in a comment to whatever declaration
    happens to carry it.  :func:`citation_graph` is the repaired reader;
    ``studies/CITATION_SCOPE_STUDY.md`` measures both against the elaborator.

    Cached on disk by the digest of the Lean development, so a cold process
    does not re-derive it.
    """
    from ..derived import DerivedStore

    def _inputs() -> object:
        from . import lean_tree as _lt
        return _lt.lean_files()

    store = DerivedStore("lean_legacy_citation_graph", _inputs, schema=1)  # type: ignore[arg-type]

    def compute() -> object:
        index = citation_index()
        return {d.name: sorted(_cited_names(d, index))
                for d in declarations()}

    payload = store.cached(compute)
    return {str(name): frozenset(targets)
            for name, targets in dict(payload).items()}


# ===========================================================================
#  Scope-aware citations (Phase 101)
# ===========================================================================
#
# Lean resolves an identifier in a fixed order, and the repaired reader follows
# the parts of that order a line reader can see:
#
# 1. a **local** -- a name bound by the declaration itself (a signature binder,
#    a quantifier, a ``fun``, a tactic that introduces a hypothesis, a match
#    arm) or by a ``variable`` line of the file -- shadows every declaration;
# 2. otherwise ``x`` names ``P.x`` for the *longest* prefix ``P`` of the
#    citing declaration's own name that makes ``P.x`` a declaration, then any
#    namespace an ``open`` line of the file has made visible, then the root;
# 3. a dotted token ``h.trans`` whose head is a local is field notation on a
#    local, whose target depends on a type the reader cannot see: not read.
#
# Nothing is resolved by a short name that is not in scope, and no text inside
# a comment or a string literal is read at all.

_BINDER_GROUP = re.compile(
    r"[({⦃\[]\s*((?:[A-Za-z_][\w'!?]*\s+)*[A-Za-z_][\w'!?]*)\s*:(?!=)")
# Last altered 31 October 2026 (repository check): the identifier inside
# ``_QUANT`` is possessive (``*+``).  Without it a quantifier with no
# delimiter after it (``funext centerCol_eq_fast`` followed by blank lines,
# say) made the engine try every split of every identifier -- exponential in
# the identifier's length -- and the citation graph never finished on the
# 8,996 declarations of the tree since the Rule30 files arrived (8 of them
# never returned).  Of the delimiters only ``in`` after a ``'``, ``!`` or
# ``?`` could begin inside an identifier, so the matches are unchanged in
# practice: on every declaration where the old pattern returns within a
# second (8,988 of 8,996), the two patterns give identical matches.
_QUANT = re.compile(
    r"(?:(?<![\w'])(?:fun|λ)|∀|∃!|∃|∑|∏|⋃|⋂|⨆|⨅|Σ|Π)"
    r"((?:\s*(?:[A-Za-z_][\w'!?]*+|[⟨⟩(),_]))+?)\s*(?:,|=>|↦|:|∈|∉|⊆|<|≤|>|≥|\bin\b)")
_TACTIC_BINDER = re.compile(
    r"(?<![\w.'])(?:intro|intros|rintro|introv|obtain|rcases|cases'|"
    r"induction'|with|let|have|set|generalize|refine'?|choose|lift|"
    r"by_cases|by_contra|by_contra!|contrapose!|push_neg\s+at|ext|funext|"
    r"rename_i|next|case)\b([^\n:=;]*)")
_MATCH_ARM = re.compile(r"\|\s*([^\n=|]*?)=>")
_IDENT_ONLY = re.compile(r"[A-Za-z_][\w'!?]*")
_STRING = re.compile(r'"(?:[^"\\\n]|\\.)*"')
_OPEN = re.compile(r"^\s*open\s+(?:scoped\s+)?([^\n]*?)(?:\s+in)?\s*$")
_VARIABLE = re.compile(r"^\s*variable\b(.*)$")

#: Words that can follow a binder keyword without being bound.
_NOT_BOUND = frozenset({
    "fun", "at", "using", "only", "with", "in", "this", "from", "by", "then",
    "else", "if", "do", "Type", "Sort", "Prop", "show", "rfl", "simp", "_",
})


def strip_comments_and_strings(text: str) -> str:
    """``text`` with every comment and string literal replaced by spaces.

    Block comments nest (``/- /- -/ -/``), a documentation comment is one of
    them, and a line comment runs to the end of its line.  Line breaks are
    kept so the line structure the binder readers rely on survives.
    """
    out: List[str] = []
    depth = 0
    i = 0
    n = len(text)
    while i < n:
        if depth == 0 and text.startswith("--", i):
            j = text.find("\n", i)
            if j < 0:
                break
            i = j
            continue
        if text.startswith("/-", i):
            depth += 1
            i += 2
            out.append("  ")
            continue
        if depth > 0 and text.startswith("-/", i):
            depth -= 1
            i += 2
            out.append("  ")
            continue
        ch = text[i]
        out.append(ch if depth == 0 or ch == "\n" else " ")
        i += 1
    code = "".join(out)
    return _STRING.sub(lambda m: " " * len(m.group(0)), code)


def _idents(fragment: str) -> List[str]:
    return [t for t in _IDENT_ONLY.findall(fragment) if t not in _NOT_BOUND]


def bound_names(text: str) -> frozenset:
    """Every name a fragment of Lean binds locally, as a line reader sees it.

    Signature and instance binders ``(x y : T)``, ``{x}``-style groups with a
    type, quantifier and lambda binders up to their delimiter, the names a
    tactic introduces (``intro``, ``obtain``, ``rcases``, ``with``, ``have``,
    ``let``, ``set``, ...) and the variables of a match arm.  It over-binds
    rather than under-binds -- a type ascription ``(f x : T)`` reads ``f`` as
    bound -- and :func:`citation_audit` measures what that costs against the
    elaborator.
    """
    found = set()
    for match in _BINDER_GROUP.finditer(text):
        found.update(_idents(match.group(1)))
    for match in _QUANT.finditer(text):
        found.update(_idents(match.group(1)))
    for match in _TACTIC_BINDER.finditer(text):
        found.update(_idents(match.group(1)))
    for match in _MATCH_ARM.finditer(text):
        words = _idents(match.group(1))
        # ``| ctor a b =>`` binds what follows the constructor; ``| a =>`` and
        # ``| a, b =>`` bind their variables
        if len(words) > 1 and "," not in match.group(1):
            words = words[1:]
        found.update(words)
    return frozenset(found)


@dataclass(frozen=True)
class FileScope:
    """What a file makes visible to one of its declarations."""

    opens: Tuple[str, ...]        # namespaces made visible by ``open``
    variables: frozenset          # names bound by ``variable`` lines


_scope_cache: Optional[Dict[Tuple[str, int], FileScope]] = None


def file_scopes() -> Dict[Tuple[str, int], FileScope]:
    """For every declaration ``(file, line)``, the opens and variables above it.

    A line reader again: every ``open`` and ``variable`` line at or above the
    declaration in the same file counts, whatever section it sat in.  An
    ``open X in`` that governs a single declaration counts for the rest of the
    file.  Both approximations widen the scope, never narrow it.
    """
    global _scope_cache
    if _scope_cache is not None:
        return _scope_cache
    root = lean_root()
    out: Dict[Tuple[str, int], FileScope] = {}
    if root is None:
        _scope_cache = out
        return out
    lines_of: Dict[str, List[str]] = {}
    for d in declarations():
        if d.file not in lines_of:
            text = strip_comments_and_strings(
                (root / d.file).read_text(encoding="utf-8"))
            lines_of[d.file] = text.splitlines()
    for file, lines in lines_of.items():
        opens: List[str] = []
        variables: set = set()
        stack: List[str] = []
        marks: Dict[int, FileScope] = {}
        for number, line in enumerate(lines, 1):
            m = _OPEN.match(line)
            if m:
                for name in m.group(1).split():
                    if name in ("scoped", "in") or name.startswith("("):
                        continue
                    opens.append(name)
                    # an ``open`` inside a namespace also opens it relative
                    # to that namespace
                    for k in range(len(stack), 0, -1):
                        opens.append(".".join(stack[:k]) + "." + name)
            v = _VARIABLE.match(line)
            if v:
                for match in _BINDER_GROUP.finditer(v.group(1)):
                    variables.update(_idents(match.group(1)))
            if line.startswith("namespace "):
                stack.extend(line.split()[1].split("."))
            elif line.startswith("end ") and stack:
                closing = line.split()[1].split(".")
                if stack[-len(closing):] == closing:
                    del stack[-len(closing):]
            marks[number] = FileScope(tuple(dict.fromkeys(opens)),
                                      frozenset(variables))
        for d in declarations():
            if d.file == file:
                out[(file, d.line)] = marks.get(
                    d.line, FileScope((), frozenset()))
    _scope_cache = out
    return out


def resolve_in_scope(token: str, scope_name: str, opens: Sequence[str],
                     full: "frozenset | set") -> Optional[str]:
    """The declaration ``token`` names from inside ``scope_name``, or ``None``.

    Tries ``P.token`` for every prefix ``P`` of ``scope_name`` from the
    longest down, then ``O.token`` for every opened namespace ``O``, then
    ``token`` at the root -- Lean's order for a name that is not a local.
    """
    parts = scope_name.split(".") if scope_name else []
    for k in range(len(parts), 0, -1):
        candidate = ".".join(parts[:k]) + "." + token
        if candidate in full:
            return candidate
    for opened in opens:
        candidate = opened + "." + token
        if candidate in full:
            return candidate
    if token in full:
        return token
    return None


def scoped_candidates(decl: Declaration, full: "frozenset | set",
                      scope: Optional[FileScope] = None
                      ) -> Tuple[Tuple[str, ...], ...]:
    """For each identifier ``decl`` reads that is not a local, every
    declaration it could denote, in Lean's order.

    :func:`scoped_cited_names` takes the first of each list.  A reader of a
    sub-corpus takes the first that survives in it -- which is how
    ``corpus_resample.held_fixed_report`` rebuilds the graph without a file
    exactly, without re-reading any source.
    """
    scope = scope or FileScope((), frozenset())
    text = strip_comments_and_strings(decl.statement + "\n" + decl.body)
    local = bound_names(text) | scope.variables
    own = decl.name.rsplit(".", 1)[0] if "." in decl.name else ""
    parts = own.split(".") if own else []
    prefixes = [".".join(parts[:k]) for k in range(len(parts), 0, -1)]
    out = []
    for token in set(_TOKEN.findall(text)):
        token = token.rstrip(".")
        if not token or token.split(".", 1)[0] in local:
            continue
        found = [c for c in ([p + "." + token for p in prefixes]
                             + [o + "." + token for o in scope.opens]
                             + [token]) if c in full]
        # a token whose first reading is the declaration itself is a
        # recursive call, not a citation, whatever else it could denote
        if found and found[0] != decl.name:
            out.append(tuple(c for c in dict.fromkeys(found)
                             if c != decl.name))
    return tuple(sorted(out))


def scoped_cited_names(decl: Declaration, full: "frozenset | set",
                       scope: Optional[FileScope] = None) -> frozenset:
    """Which declarations of the development ``decl`` names, in Lean's scope.

    Comments and strings are dropped, locals shadow, and every remaining
    identifier is resolved by :func:`resolve_in_scope` from the declaration's
    own name (Lean opens that prefix for the body: ``theorem Foo.bar`` sees
    ``Foo``'s declarations unqualified).
    """
    scope = scope or FileScope((), frozenset())
    text = strip_comments_and_strings(decl.statement + "\n" + decl.body)
    local = bound_names(text) | scope.variables
    own = decl.name.rsplit(".", 1)[0] if "." in decl.name else ""
    found = set()
    for token in _TOKEN.findall(text):
        token = token.rstrip(".")
        head = token.split(".", 1)[0]
        if head in local:
            continue
        target = resolve_in_scope(token, own, scope.opens, full)
        if target is not None and target != decl.name:
            found.add(target)
    return frozenset(found)


@memo
def declaration_names() -> frozenset:
    """Every full name of the development, as a set.

    Served from the stored book when it is present, so an answering path
    that only needs the names does not walk the development.  Falls back to
    the tree when no book is available.
    """
    stored = _lb.declaration_names()
    if stored:
        return stored
    return frozenset(d.name for d in declarations())


#: The scope a free goal is read in: the root, with the development's own
#: namespace open -- what a goal stated "against the GLM development" sees.
GOAL_OPENS: Tuple[str, ...] = ("GLM",)


def goal_citations(text: str, exclude: Optional[str] = None) -> frozenset:
    """The declarations a free goal names, read in :data:`GOAL_OPENS` scope.

    A goal has no namespace of its own, so nothing resolves through a prefix;
    locals of the goal shadow as in a declaration.
    """
    full = declaration_names()
    code = strip_comments_and_strings(text)
    local = bound_names(code)
    found = set()
    for token in _TOKEN.findall(code):
        token = token.rstrip(".")
        if token.split(".", 1)[0] in local:
            continue
        target = resolve_in_scope(token, "", GOAL_OPENS, full)
        if target is not None and target != exclude:
            found.add(target)
    return frozenset(found)


@memo
def citation_graph() -> Dict[str, frozenset]:
    """For every declaration, the set of development declarations it names.

    Read in Lean's scope since Phase 101 (:func:`scoped_cited_names`); the
    reading before it is :func:`legacy_citation_graph`, kept as the record.

    Cached on disk by the digest of the Lean development, so a cold process
    does not re-derive it.
    """
    from ..derived import DerivedStore

    def _inputs() -> object:
        from . import lean_tree as _lt
        return _lt.lean_files()

    store = DerivedStore("lean_citation_graph", _inputs, schema=1)  # type: ignore[arg-type]

    def compute() -> object:
        full = declaration_names()
        scopes = file_scopes()
        return {d.name: sorted(scoped_cited_names(
            d, full, scopes.get((d.file, d.line))))
                for d in declarations()}

    payload = store.cached(compute)
    return {str(name): frozenset(targets)
            for name, targets in dict(payload).items()}


def _clamp(value: int) -> int:
    return CAP if value > CAP else (0 if value < 0 else value)


def features_of(decl: Declaration, cites: int = 0, cited_by: int = 0
                ) -> Tuple[int, ...]:
    """The 24 structural counts of one declaration.

    Only the *statement* supplies the syntactic counts: a proof is a route to a
    result, not the result, and two proofs of one theorem should address the
    same point.  The two citation counts come from the whole development and
    are supplied by the caller, which has the graph.
    """
    s = decl.statement
    words = type_words(s)
    vector = (
        _count(s, "∀"),
        _count(s, "∃"),
        _count(s, "→", "->"),
        _count(s, "↔", "<->"),
        _count(s, "∧"),
        _count(s, "∨"),
        _count(s, "¬", "≠"),
        _statement_equalities(s),
        _count(s, "≤", "≥", "<", ">") - _count(s, "<->", "->"),
        _count(s, "∣", "%"),
        _count(s, "∑", "∏"),
        len(_NUMERAL.findall(s)),
        s.count("("),
        _count(s, "ℕ") + words["Nat"],
        _count(s, "ℤ") + words["Int"],
        _count(s, "ℚ", "ℝ") + words["Rat"] + words["Real"],
        words["Fin"],
        words["Finset"] + words["Set"] + words["List"] + words["Multiset"],
        words["Prop"] + words["Bool"] + words["Decidable"],
        len(s.split()) // 4,
        cites,
        cited_by,
        decl.namespace.count(".") + (1 if decl.namespace else 0),
        KIND_CODE.get(decl.kind, 6),
    )
    return tuple(_clamp(v) for v in vector)


def feature_vectors() -> Dict[str, Tuple[int, ...]]:
    """The feature vector of every declaration the tree holds, from the tree.

    The citation counts are the current graph's; a declaration the graph does
    not name is cited 0 times and cites 0, which is what the graph says about
    it rather than an error.
    """
    graph = citation_graph()
    fan_out: Dict[str, int] = {name: 0 for name in graph}
    for targets in graph.values():
        for target in targets:
            fan_out[target] = fan_out.get(target, 0) + 1
    return {d.name: features_of(d, len(graph.get(d.name, ())),
                                fan_out.get(d.name, 0))
            for d in declarations()}


@memo
def feature_table() -> Dict[str, Tuple[int, ...]]:
    """Every declaration's feature vector, citation counts included.

    Served from the stored book when it carries features, so an answering
    path that only needs the vectors does not walk the development.  Falls
    back to recomputing from the tree when no book (or no stored features)
    is available.

    *Last altered 4 December 2026 (the agent-development round):* the stored
    table is served only when its names **are** the tree's declarations.  It
    is keyed by declaration name, so a Lean file added or removed since the
    book was written makes it a table of a different tree -- and reusing it
    is what raised ``KeyError: 'GLM.AdversarialDialogue.HeadSet'`` in
    ``corpus --refresh`` on a tree where that file had returned and the
    ``GLM.CentWheels.Supplied.W21_*`` declarations had gone.  A stored result
    is reused only where it describes what it is reused for (D4).
    """
    stored = _lb.features()
    if stored:
        names = {d.name for d in declarations()}
        if set(stored) == names:
            return {name: tuple(vec) for name, vec in stored.items()}
    return feature_vectors()


# ===========================================================================
#  Quantising to the lattice
# ===========================================================================

def quantise(vector: Sequence[int]) -> Tuple[int, ...]:
    """The nearest Leech point to ``SCALE`` times a feature vector.

    Decoded through the LLVQ class table
    (:func:`glm_universal.reasoning.llvq_table.nearest_lattice_point_table`),
    which is the same objective the 4,096-word scan in
    :func:`glm_universal.reasoning.analogy.nearest_lattice_point` minimises,
    with the scan replaced by 128 class minima and a bound.  The scan is kept
    as the thing to agree with rather than deleted:
    :func:`glm_universal.reasoning.llvq_table.corpus_report` decodes the whole
    corpus both ways and requires every address to be unchanged, and
    ``tests/test_llvq_table.py`` fails if one moves.
    """
    scaled = [Fraction(int(v) * SCALE) for v in vector]
    return tuple(int(c) for c in
                 llvq_table.nearest_lattice_point_table(scaled).point)


def name_hash_vector(name: str) -> Tuple[int, ...]:
    """The determinism-only control: 24 coordinates out of SHA-256.

    The bytes are reduced modulo ``CAP + 1`` so that the control lives in the
    same box as the feature vectors and the comparison is about *what the
    coordinates know*, not about their size.
    """
    return integrity.byte_vector(name, 24, CAP + 1)


def squared_distance(a: Sequence[int], b: Sequence[int]) -> int:
    """Squared Euclidean distance -- an integer, since both are integer points.

    Computed with ``map`` over the coordinates (the retrieval censuses call
    this tens of millions of times); for anything other than two integer
    points the original coordinate-by-coordinate ``int`` reading is used, so
    the value is the same either way.
    """
    if type(a) is tuple and type(b) is tuple:
        diffs = list(map(_sub, a, b))
        total = sum(map(_mul, diffs, diffs))
        if type(total) is int:
            return total
    return sum((int(x) - int(y)) ** 2 for x, y in zip(a, b))


def describe_address(point: Sequence[int]) -> Dict[str, object]:
    """Read a lattice point back as the sentence it was made from.

    Divides by :data:`SCALE`, rounds each coordinate to the nearest integer and
    names the result.  ``exact`` records whether every coordinate landed within
    half a scale unit, which is the condition under which the read-back is the
    original feature vector.
    """
    recovered = []
    residuals = []
    for value in point:
        magnitude = abs(int(value))
        # nearest integer to |value|/SCALE, ties away from zero, then signed:
        # integer floor division rounds towards minus infinity, so the sign is
        # taken out before dividing and put back afterwards
        q = (2 * magnitude + SCALE) // (2 * SCALE)
        if int(value) < 0:
            q = -q
        recovered.append(q)
        residuals.append(int(value) - q * SCALE)
    exact = all(abs(r) * 2 <= SCALE for r in residuals)
    return {
        "recovered": tuple(recovered),
        "residuals": tuple(residuals),
        "max_residual": max((abs(r) for r in residuals), default=0),
        "within_half_step": exact,
        "reading": {name: value
                    for name, value in zip(FEATURE_NAMES, recovered)},
    }


def sentence(features: Sequence[int]) -> str:
    """A one-line English reading of a feature vector.

    This is the "speaking Lean" surface: what the machine can say about a
    declaration knowing only its address.
    """
    f = dict(zip(FEATURE_NAMES, (int(v) for v in features)))
    kinds = {1: "a theorem", 2: "a definition", 3: "a structure",
             4: "an instance", 5: "an example"}
    parts = [kinds.get(f["kind"], "a declaration")]
    if f["forall"]:
        parts.append(f"universally quantified ({f['forall']}x)")
    if f["exists"]:
        parts.append(f"with {f['exists']} existential(s)")
    shape = []
    if f["iff"]:
        shape.append("a biconditional")
    if f["equality"]:
        shape.append(f"{f['equality']} equality/-ies")
    if f["order"]:
        shape.append(f"{f['order']} order relation(s)")
    if f["divisibility"]:
        shape.append("a divisibility")
    if shape:
        parts.append("stating " + ", ".join(shape))
    carriers = [label for key, label in
                (("nat", "N"), ("int", "Z"), ("rat_real", "Q/R"),
                 ("fin", "Fin"), ("collection", "a collection"),
                 ("prop_bool", "Prop/Bool"))
                if f[key]]
    if carriers:
        parts.append("over " + ", ".join(carriers))
    if f["big_operator"]:
        parts.append("with a big operator")
    parts.append(f"citing {f['cites']} and cited by {f['cited_by']}")
    return ", ".join(parts)


# ===========================================================================
#  The stored address book
# ===========================================================================

class Decoder:
    """:func:`quantise`, with every answer it has already given kept.

    The whole reason a rebuild of the address book is expensive is that it
    decodes once per declaration, and a decode is the slow step.  But the
    address is a function of the **feature vector** and of nothing else: two
    declarations with the same vector have the same address, by
    ``GLM.Address.address_congr``, and the same declaration in an unchanged
    file has the same vector as before.  So an answer may be reused exactly
    when the vector is one that has already been decoded -- within this
    rebuild, or in the stored book of the previous one.

    That is what makes the rebuild incremental without weakening it: adding a
    file re-decodes the vectors that file introduces and nothing else.  The
    reuse is *checked* rather than trusted -- :meth:`audit` re-decodes a stated
    number of the reused answers and reports any that moved, and the rebuild
    records that count in its report.

    ``seed`` is the vector-to-point table to start from; a seed taken from a
    book written at a different :data:`SCALE` or :data:`CAP` is not admissible
    and the callers below check that before offering one.
    """

    def __init__(self, seed: Optional[Mapping[Sequence[int],
                                              Sequence[int]]] = None) -> None:
        self.table: Dict[Tuple[int, ...], Tuple[int, ...]] = {}
        if seed:
            for vector, point in seed.items():
                self.table[tuple(int(v) for v in vector)] = \
                    tuple(int(c) for c in point)
        self.seeded = len(self.table)
        self.reused = 0
        self.decoded = 0

    def __call__(self, vector: Sequence[int]) -> Tuple[int, ...]:
        key = tuple(int(v) for v in vector)
        found = self.table.get(key)
        if found is not None:
            self.reused += 1
            return found
        point = quantise(key)
        self.table[key] = point
        self.decoded += 1
        return point

    def audit(self, count: int) -> Dict[str, object]:
        """Re-decode ``count`` of the answers held, and report any that moved.

        The sample is the first ``count`` vectors in sorted order, so it is the
        same sample on every run: an audit that varies is an audit that cannot
        be compared with the last one.
        """
        sample = sorted(self.table)[:max(0, int(count))]
        moved = [vector for vector in sample
                 if quantise(vector) != self.table[vector]]
        return {"audited": len(sample), "moved": tuple(moved),
                "holds": not moved}


def _seed_from(book: Optional[Mapping[str, object]]
               ) -> Tuple[Dict[Tuple[int, ...], Tuple[int, ...]],
                          Dict[Tuple[int, ...], Tuple[int, ...]]]:
    """The two vector-to-point tables a stored book licenses reusing.

    Nothing is taken from a book written under a different schema, scale or
    cap: those decide what the decoder was asked, and an answer to a different
    question is not an answer.  The hash-control seed is keyed by the *vector*
    rather than by the name, so it is the same kind of statement as the other
    one -- this vector decodes to this point -- and a renamed declaration is
    simply a vector that is not in the table.
    """
    empty: Dict[Tuple[int, ...], Tuple[int, ...]] = {}
    if not book:
        return empty, dict(empty)
    if (book.get("schema") != SCHEMA or book.get("scale") != SCALE
            or book.get("cap") != CAP):
        return empty, dict(empty)
    features = book.get("features") or {}
    stored = book.get("addresses") or {}
    feature_points = stored.get("feature") or {}
    hash_points = stored.get("hash_control") or {}
    feature_seed = {
        tuple(int(v) for v in vector): tuple(int(c) for c in
                                             feature_points[name])
        for name, vector in features.items() if name in feature_points}
    hash_seed = {
        name_hash_vector(name): tuple(int(c) for c in point)
        for name, point in hash_points.items()}
    return feature_seed, hash_seed


def compute_address_book(previous: Optional[Mapping[str, object]] = None,
                         reuse: bool = True, audit: int = 0
                         ) -> Tuple[Dict[str, object], Dict[str, object]]:
    """The address book, and a report of how much of it had to be decoded.

    With ``reuse`` the stored book is used as a seed for the decoder, so only
    the feature vectors that are *new* cost a decode; with ``reuse=False``
    every address is decoded from nothing, which is what the audit in
    ``tests/test_lean_address.py`` compares against.
    """
    table = feature_table()
    order = [d.name for d in declarations()]
    meta = {d.name: {"kind": d.kind, "file": d.file, "line": d.line,
                     "namespace": d.namespace,
                     "statement": d.statement.strip()[:STATEMENT_CHARS]}
            for d in declarations()}
    seed = ({}, {})
    if reuse:
        seed = _seed_from(previous if previous is not None else address_book())
    feature_decoder = Decoder(seed[0])
    hash_decoder = Decoder(seed[1])
    feature_addresses = {}
    hash_addresses = {}
    for name in order:
        feature_addresses[name] = list(feature_decoder(table[name]))
        hash_addresses[name] = list(hash_decoder(name_hash_vector(name)))
    book = {
        "schema": SCHEMA,
        "scale": SCALE,
        "cap": CAP,
        "tree_digest": tree_digest(),
        "order": order,
        "declarations": meta,
        "features": {name: list(table[name]) for name in order},
        "addresses": {
            "feature": feature_addresses,
            "hash_control": hash_addresses,
        },
    }
    report = {
        "declarations": len(order),
        "reuse": bool(reuse),
        "seeded": feature_decoder.seeded + hash_decoder.seeded,
        "decoded": feature_decoder.decoded + hash_decoder.decoded,
        "reused": feature_decoder.reused + hash_decoder.reused,
        "feature": {"decoded": feature_decoder.decoded,
                    "reused": feature_decoder.reused},
        "hash_control": {"decoded": hash_decoder.decoded,
                         "reused": hash_decoder.reused},
        "audit": feature_decoder.audit(audit),
    }
    return book, report


def write_address_book(path: Optional[Path] = None, reuse: bool = True,
                       audit: int = 0) -> Path:
    """Rebuild the address book and store it beside its tree digest."""
    return Path(str(rebuild_address_book(path, reuse=reuse,
                                         audit=audit)["path"]))


def rebuild_address_book(path: Optional[Path] = None, reuse: bool = True,
                         audit: int = 0) -> Dict[str, object]:
    """Rebuild the book, write it, and report what the rebuild cost.

    The report is the point of the incremental path: it says how many of the
    addresses were decoded and how many were reused, so "the rebuild was
    cheap" is a number rather than an impression.
    """
    target = Path(path) if path is not None else DATA_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    book, report = compute_address_book(reuse=reuse, audit=audit)
    target.write_text(json.dumps(book, indent=1, sort_keys=True) + "\n",
                      encoding="utf-8")
    out = dict(report)
    out["path"] = str(target)
    return out


_book_cache: Optional[Dict[str, object]] = None


def address_book(refresh: bool = False) -> Optional[Dict[str, object]]:
    """The stored address book, or ``None`` if it has never been written."""
    global _book_cache
    if _book_cache is not None and not refresh:
        return _book_cache
    if not DATA_PATH.exists():
        return None
    _book_cache = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return _book_cache


def cache_state() -> Dict[str, object]:
    """Is the stored address book still a description of the sources?

    This is the sign-off test in miniature: the digest recorded when the book
    was written, the digest of the tree now, and a verdict.
    """
    book = address_book()
    live = tree_digest()
    if book is None:
        return {"present": False, "fresh": False, "live_digest": live,
                "stored_digest": None, "verdict": "absent"}
    stored = book.get("tree_digest")
    fresh = (stored == live and book.get("schema") == SCHEMA
             and book.get("scale") == SCALE and book.get("cap") == CAP)
    return {"present": True, "fresh": fresh, "live_digest": live,
            "stored_digest": stored,
            "verdict": "fresh" if fresh else "stale"}


def addresses(scheme: str = "feature") -> Dict[str, Tuple[int, ...]]:
    """The stored addresses of one scheme, as tuples.

    ``shuffled`` is derived here rather than stored: it is the ``feature``
    addresses re-assigned by a deterministic permutation.
    """
    book = address_book()
    if book is None:
        return {}
    if scheme in ("feature", "hash_control"):
        return {name: tuple(point)
                for name, point in book["addresses"][scheme].items()}
    if scheme == "shuffled":
        order = list(book["order"])
        points = [tuple(book["addresses"]["feature"][name]) for name in order]
        permuted = _seeded_permutation(len(order))
        return {order[i]: points[permuted[i]] for i in range(len(order))}
    raise ValueError(f"unknown scheme {scheme!r}")


SCHEMES = ("feature", "hash_control", "shuffled")


def _seeded_permutation(n: int) -> List[int]:
    """A deterministic permutation of ``range(n)`` -- the null model.

    Supplied by :mod:`glm_universal.integrity`, because a shuffle needs a
    reproducible pseudo-random stream and the core computes no digests.  The
    permutation carries no information about the declarations it reorders;
    that is exactly its purpose.
    """
    return integrity.seeded_permutation(n, "glm-lean-address-null")


# ===========================================================================
#  Measurements
# ===========================================================================

def injectivity(scheme: str = "feature") -> Dict[str, object]:
    """How many declarations share an address -- the conflation of the layer."""
    table = addresses(scheme)
    buckets: Dict[Tuple[int, ...], List[str]] = {}
    for name, point in table.items():
        buckets.setdefault(point, []).append(name)
    classes = sorted(buckets.values(), key=lambda names: (-len(names), names[0]))
    collided = [names for names in classes if len(names) > 1]
    conflated = sum(len(names) for names in collided)
    total = len(table)
    book = address_book()
    distinct_features = (
        len({tuple(book["features"][name]) for name in table})
        if book is not None else 0)
    return {
        "declarations": total,
        "distinct_feature_vectors": distinct_features,
        "quantisation_adds_no_conflation": distinct_features == len(buckets),
        "distinct_addresses": len(buckets),
        "collision_classes": len(collided),
        "declarations_conflated": conflated,
        "injective": not collided,
        "distinct_rate": Fraction(len(buckets), total) if total else Fraction(0),
        "largest_class_size": len(classes[0]) if classes else 0,
        "largest_class": tuple(classes[0]) if classes else (),
    }


def round_trip_report(scheme: str = "feature") -> Dict[str, object]:
    """How often the feature vector survives the trip to the lattice and back."""
    book = address_book()
    if book is None:
        return {"checked": 0, "exact": 0, "exact_rate": Fraction(0)}
    table = addresses(scheme)
    exact = 0
    worst = 0
    worst_name = ""
    coordinate_errors = 0
    for name, point in table.items():
        original = tuple(book["features"][name])
        reading = describe_address(point)
        if reading["recovered"] == original:
            exact += 1
        errors = sum(1 for a, b in zip(reading["recovered"], original) if a != b)
        coordinate_errors += errors
        if errors > worst:
            worst, worst_name = errors, name
    total = len(table)
    return {
        "checked": total,
        "exact": exact,
        "exact_rate": Fraction(exact, total) if total else Fraction(0),
        "coordinate_errors": coordinate_errors,
        "coordinates_checked": 24 * total,
        "worst_declaration": worst_name,
        "worst_coordinate_errors": worst,
    }


def _group_squared_distance_sum(points: Sequence[Sequence[int]]) -> int:
    """``sum over i<j of |x_i - x_j|^2`` for a group of integer points.

    Computed by the identity

        sum_{i<j} |x_i - x_j|^2  =  n * sum_i |x_i|^2  -  |sum_i x_i|^2,

    which is Lagrange's identity written for a point set: expanding the square
    on the left gives ``2n * sum |x_i|^2 - 2 |sum x_i|^2`` over all ordered
    pairs, and the unordered pairs are half of that.  Every term is an integer,
    so this is the same number the pairwise loop produced -- and it costs one
    pass over the points rather than one pass over their pairs, which is what
    makes the pair statistics free rather than quadratic.
    """
    count = len(points)
    if count < 2:
        return 0
    norm_total = 0
    centre = [0] * len(points[0])
    for point in points:
        for index, value in enumerate(point):
            norm_total += value * value
            centre[index] += value
    return count * norm_total - sum(value * value for value in centre)


def _pair_statistics(scheme: str) -> Dict[str, object]:
    """Mean squared address distance, same file against different file."""
    book = address_book()
    table = addresses(scheme)
    names = [n for n in book["order"] if n in table] if book else []
    files = {n: book["declarations"][n]["file"] for n in names} if book else {}
    by_file: Dict[str, List[Tuple[int, ...]]] = {}
    for name in names:
        by_file.setdefault(files[name], []).append(table[name])
    total = len(names)
    total_pairs = total * (total - 1) // 2
    same_count = sum(len(group) * (len(group) - 1) // 2
                     for group in by_file.values())
    cross_count = total_pairs - same_count
    all_total = _group_squared_distance_sum([table[n] for n in names])
    same_total = sum(_group_squared_distance_sum(group)
                     for group in by_file.values())
    cross_total = all_total - same_total
    same_mean = Fraction(same_total, same_count) if same_count else Fraction(0)
    cross_mean = Fraction(cross_total, cross_count) if cross_count else Fraction(0)
    return {
        "same_file_pairs": same_count,
        "cross_file_pairs": cross_count,
        "same_file_mean_squared_distance": same_mean,
        "cross_file_mean_squared_distance": cross_mean,
        "ratio": (same_mean / cross_mean) if cross_mean else Fraction(0),
    }


def nearest_points(points: Sequence[Sequence[int]]
                   ) -> Dict[Tuple[int, ...], Tuple[int, Tuple[Tuple[int, ...], ...]]]:
    """For each distinct point, its nearest others and how far, exactly.

    The answer is the one the all-pairs loop gives -- every point at the
    minimal squared distance, ties included -- and it is reached without
    looking at every pair.  Two exact bounds do the pruning, and neither can
    discard a point that the full distance would have kept:

    * the points are held in order of their most spread-out coordinate, so
      scanning outwards from a point can stop in a direction as soon as the
      gap in that coordinate alone exceeds the best distance found so far;
    * before the 24-coordinate distance is computed, the four most spread-out
      coordinates give a lower bound on it, and a candidate whose bound
      already exceeds the best is skipped.

    Both are lower bounds on the true squared distance, so the minimum and its
    full set of ties are unchanged.  :func:`nearest_points_exhaustive` is the
    same answer computed by brute force, and the two are checked against each
    other.

    Since 31 Oct 2026 the search first tries :func:`_nearest_points_packed`,
    the same all-pairs answer computed a coordinate column at a time on
    packed integers; at 9,341 declarations the pruning above leaves the
    evenly spread SHA-256 control almost unpruned (minutes), while the packed
    form takes seconds.  The scan remains the fallback.
    """
    distinct = sorted({tuple(point) for point in points})
    if len(distinct) < 2:
        return {point: (0, ()) for point in distinct}
    packed = _nearest_points_packed(distinct)
    if packed is not None:
        return packed
    return _nearest_points_scan(distinct)


def _nearest_points_scan(distinct: Sequence[Tuple[int, ...]]
                         ) -> Dict[Tuple[int, ...], Tuple[int, Tuple[Tuple[int, ...], ...]]]:
    """The pruned outward scan of :func:`nearest_points`, on distinct points.

    Used when :func:`_nearest_points_packed` cannot hold the coordinates;
    checked against :func:`nearest_points_exhaustive` on its own.
    """
    if len(distinct) < 2:
        return {point: (0, ()) for point in distinct}
    width = len(distinct[0])
    spread = [max(p[k] for p in distinct) - min(p[k] for p in distinct)
              for k in range(width)]
    order = sorted(range(width), key=lambda k: (-spread[k], k))
    lead = order[0]
    guards = order[1:4]
    ordered = sorted(distinct, key=lambda p: p[lead])
    count = len(ordered)
    out: Dict[Tuple[int, ...], Tuple[int, Tuple[Tuple[int, ...], ...]]] = {}
    for index, point in enumerate(ordered):
        anchor = point[lead]
        guarded = [point[k] for k in guards]
        best: Optional[int] = None
        winners: List[Tuple[int, ...]] = []
        for step in (1, -1):
            cursor = index + step
            while 0 <= cursor < count:
                other = ordered[cursor]
                gap = other[lead] - anchor
                bound = gap * gap
                if best is not None and bound > best:
                    break
                if best is not None:
                    for position, value in zip(guards, guarded):
                        difference = other[position] - value
                        bound += difference * difference
                    if bound > best:
                        cursor += step
                        continue
                distance = squared_distance(point, other)
                if best is None or distance < best:
                    best, winners = distance, [other]
                elif distance == best:
                    winners.append(other)
                cursor += step
        out[point] = (best if best is not None else 0,
                      tuple(sorted(winners)))
    return out


#: Width in bits of one packed field in :func:`_nearest_points_packed`.
_FIELD_BITS = 64


def _pack_fields(values: Sequence[int]) -> int:
    """One integer holding ``values`` as consecutive 64-bit fields, low first."""
    fields = array("Q", values)
    if sys.byteorder == "big":
        fields.byteswap()
    return int.from_bytes(fields.tobytes(), "little")


def _unpack_fields(number: int, count: int) -> "array[int]":
    """The ``count`` 64-bit fields of ``number``, low first."""
    fields = array("Q")
    fields.frombytes(number.to_bytes(count * (_FIELD_BITS // 8), "little"))
    if sys.byteorder == "big":
        fields.byteswap()
    return fields


def _nearest_points_packed(distinct: Sequence[Tuple[int, ...]]
                           ) -> Optional[Dict[Tuple[int, ...],
                                              Tuple[int, Tuple[Tuple[int, ...], ...]]]]:
    """:func:`nearest_points` for points that are spread out, still exact.

    The scan in :func:`nearest_points` prunes well when the points cluster
    (the feature addresses do), but a control whose points are spread evenly
    over the lattice -- the SHA-256 digest control -- leaves the pruning
    almost nothing to discard, and the scan becomes the all-pairs loop run
    one Python step at a time.  At 9,341 declarations that is minutes.

    This is the same all-pairs answer computed a column at a time.  After a
    shift that makes every coordinate non-negative (squared distances do
    not change under a shift), each coordinate column is held as one large
    integer with one 64-bit field per point.  For a point ``p``,

        ``K + |q|^2 - 2 p.q``  for every ``q`` at once

    is ``base - 2 * sum_k p_k * column_k`` -- 24 integer multiplications --
    and ``|p - q|^2`` is that field minus ``K`` plus ``|p|^2``.  ``K`` is
    chosen so that every field stays in ``[0, 2^63)``, so no field borrows
    from or carries into its neighbour and each field is the exact integer.
    The minimum and every tie are then read off the fields.  Nothing is a
    float and nothing is approximated; :func:`nearest_points_exhaustive` is
    checked against it in ``tests/test_lean_address.py``.

    Returns ``None`` (and the caller falls back to the scan) when the
    coordinates are too large for the fields, or the platform's ``array``
    has no 64-bit unsigned type.
    """
    if array("Q").itemsize * 8 != _FIELD_BITS:
        return None
    count = len(distinct)
    width = len(distinct[0])
    low = min(min(point) for point in distinct)
    shifted = [tuple(value - low for value in point) for point in distinct]
    top = max(max(point) for point in shifted)
    room = width * top * top
    offset = 2 * room                       # K: K - 2 p.q + |q|^2 >= room > 0
    if offset + room >= 1 << (_FIELD_BITS - 1):
        return None
    columns = [_pack_fields([point[k] for point in shifted])
               for k in range(width)]
    norms = [sum(value * value for value in point) for point in shifted]
    base = _pack_fields([offset + norm for norm in norms])
    excluded = (1 << _FIELD_BITS) - 1
    out: Dict[Tuple[int, ...], Tuple[int, Tuple[Tuple[int, ...], ...]]] = {}
    for index, point in enumerate(shifted):
        dot = 0
        for k, value in enumerate(point):
            if value:
                dot += value * columns[k]
        fields = _unpack_fields(base - 2 * dot, count)
        fields[index] = excluded            # a point is not its own neighbour
        least = min(fields)
        winners = []
        at = fields.index(least)
        while True:
            winners.append(distinct[at])
            try:
                at = fields.index(least, at + 1)
            except ValueError:
                break
        best = least - offset + norms[index]
        out[distinct[index]] = (best, tuple(sorted(winners)))
    return out


def nearest_points_exhaustive(points: Sequence[Sequence[int]]
                              ) -> Dict[Tuple[int, ...], Tuple[int, Tuple[Tuple[int, ...], ...]]]:
    """:func:`nearest_points` by brute force -- the definition, not the method."""
    distinct = sorted({tuple(point) for point in points})
    out: Dict[Tuple[int, ...], Tuple[int, Tuple[Tuple[int, ...], ...]]] = {}
    for point in distinct:
        best: Optional[int] = None
        winners: List[Tuple[int, ...]] = []
        for other in distinct:
            if other == point:
                continue
            distance = squared_distance(point, other)
            if best is None or distance < best:
                best, winners = distance, [other]
            elif distance == best:
                winners.append(other)
        out[point] = (best if best is not None else 0,
                      tuple(sorted(winners)))
    return out


def _neighbour_statistics(scheme: str) -> Dict[str, object]:
    """For each declaration, is its nearest neighbour by address a relative?

    "Relative" is read two ways, neither of them baked into the feature map:
    same source file, and cited-or-citing.  Ties are counted as a hit only if
    *every* tied nearest neighbour is a relative, so the statistic cannot be
    inflated by a large collision class.

    Two declarations that quantise to the *same* address are each other's
    nearest neighbours at distance zero, so the search runs over the distinct
    addresses and the collision classes are read off directly.
    """
    book = address_book()
    table = addresses(scheme)
    names = [n for n in book["order"] if n in table] if book else []
    files = {n: book["declarations"][n]["file"] for n in names} if book else {}
    graph = citation_graph()
    linked = {n: set(graph.get(n, ())) for n in names}
    for source, targets in graph.items():
        for target in targets:
            if target in linked:
                linked[target].add(source)

    classes: Dict[Tuple[int, ...], List[str]] = {}
    for name in names:
        classes.setdefault(table[name], []).append(name)
    nearest = nearest_points([table[n] for n in names])

    same_file_hits = 0
    linked_hits = 0
    tie_total = 0
    for name in names:
        point = table[name]
        sharing = [other for other in classes[point] if other != name]
        if sharing:
            winners = sharing
        else:
            winners = [other
                       for neighbour in nearest[point][1]
                       for other in classes[neighbour]]
        tie_total += len(winners)
        if winners and all(files[w] == files[name] for w in winners):
            same_file_hits += 1
        if winners and all(w in linked[name] for w in winners):
            linked_hits += 1
    total = len(names)
    # chance: the mean probability that a uniformly chosen other declaration
    # shares a file / is linked
    chance_same = Fraction(0)
    chance_linked = Fraction(0)
    if total > 1:
        per_file: Dict[str, int] = {}
        for n in names:
            per_file[files[n]] = per_file.get(files[n], 0) + 1
        chance_same = Fraction(
            sum(per_file[files[n]] - 1 for n in names), total * (total - 1))
        chance_linked = Fraction(
            sum(len(linked[n]) for n in names), total * (total - 1))
    return {
        "declarations": total,
        "same_file_nearest": same_file_hits,
        "same_file_rate": Fraction(same_file_hits, total) if total else Fraction(0),
        "same_file_chance": chance_same,
        "linked_nearest": linked_hits,
        "linked_rate": Fraction(linked_hits, total) if total else Fraction(0),
        "linked_chance": chance_linked,
        "mean_tie_size": Fraction(tie_total, total) if total else Fraction(0),
    }


@memo
def separation_report() -> Dict[str, object]:
    """The three schemes, scored side by side on the same declarations."""
    from ..corpus.measurements import _freeze, _thaw
    from ..derived import DerivedStore

    def _inputs() -> object:
        from . import lean_tree as _lt
        return _lt.lean_files()

    store = DerivedStore("lean_separation_report", _inputs, schema=1)  # type: ignore[arg-type]

    def compute() -> object:
        out: Dict[str, object] = {}
        for scheme in SCHEMES:
            out[scheme] = {
                "pairs": _pair_statistics(scheme),
                "neighbours": _neighbour_statistics(scheme),
                "injectivity": injectivity(scheme),
            }
        feature = out["feature"]["neighbours"]
        control = out["hash_control"]["neighbours"]
        null = out["shuffled"]["neighbours"]
        out["verdict"] = {
            "feature_beats_hash_control": feature["same_file_rate"] > control["same_file_rate"],
            "feature_beats_shuffle": feature["same_file_rate"] > null["same_file_rate"],
            "feature_beats_chance": feature["same_file_rate"] > feature["same_file_chance"],
            "hash_is_chance_like":
                abs(control["same_file_rate"] - control["same_file_chance"])
                <= Fraction(1, 20),
            "linked_beats_chance": feature["linked_rate"] > feature["linked_chance"],
        }
        return _freeze(out)

    payload = store.cached(compute)
    return _thaw(payload)  # type: ignore[return-value]


#: The covering radius of the Leech lattice in this integer model.  The
#: lattice is scaled here so that its minimal squared norm is 32; in the
#: normalisation with minimum 4 the covering radius is ``sqrt(2)``, and the two
#: models differ by a factor of ``sqrt(8)``, so the radius here is exactly 4.
COVERING_RADIUS = 4


def readback_guarantee() -> Dict[str, object]:
    """Why the address *is* the feature vector, rather than approximating it.

    Quantising ``SCALE * f`` moves it by at most the covering radius, so every
    coordinate of the address is within :data:`COVERING_RADIUS` of
    ``SCALE * f_i``.  With ``SCALE >= 2 * COVERING_RADIUS`` that is at most
    half a step, so rounding the address back to the nearest multiple of
    ``SCALE`` returns ``f`` exactly -- for every declaration, not for most of
    them.  ``SCALE = 9`` clears the bound and, unlike 8, leaves the decoder
    something to do.

    The bound is a theorem (``RequestProject/GLM/Address.lean``,
    ``readback_exact``); what this function adds is the measurement that the
    corpus obeys it, and by how much room to spare.
    """
    book = address_book()
    if book is None:
        return {"available": False}
    worst = 0
    worst_name = ""
    moved = 0
    for name, point in addresses("feature").items():
        residual = describe_address(point)["max_residual"]
        if residual > worst:
            worst, worst_name = residual, name
        scaled = tuple(book["scale"] * v for v in book["features"][name])
        if tuple(point) != scaled:
            moved += 1
    return {
        "available": True,
        "scale": book["scale"],
        "covering_radius": COVERING_RADIUS,
        "scale_is_at_least_twice_radius": book["scale"] >= 2 * COVERING_RADIUS,
        "half_step": Fraction(book["scale"], 2),
        "worst_observed_residual": worst,
        "worst_declaration": worst_name,
        "moved_by_the_decoder": moved,
        "declarations": len(addresses("feature")),
        "bound_respected": worst <= COVERING_RADIUS,
        "lossless": 2 * worst <= book["scale"],
    }


def scale_sweep(scales: Sequence[int] = (4, 6, 8, 9, 12, 16),
                sample: int = 60) -> Dict[str, object]:
    """Why :data:`SCALE` is 9: fidelity against scale, measured not asserted.

    Decoding is the expensive step, so this runs on the first ``sample``
    declarations in source order.  For each scale it reports how many of them
    keep their feature vector through the round trip and how many distinct
    addresses they receive.
    """
    global SCALE
    table = feature_table()
    names = [d.name for d in declarations()][:sample]
    original = SCALE
    rows = []
    try:
        for scale in scales:
            SCALE = scale
            points = {name: quantise(table[name]) for name in names}
            exact = sum(1 for name in names
                        if describe_address(points[name])["recovered"]
                        == table[name])
            moved = sum(1 for name in names
                        if points[name]
                        != tuple(scale * v for v in table[name]))
            worst = max((describe_address(points[name])["max_residual"]
                         for name in names), default=0)
            rows.append({
                "scale": scale,
                "sample": len(names),
                "exact": exact,
                "exact_rate": Fraction(exact, len(names)) if names else Fraction(0),
                "moved_by_the_decoder": moved,
                "worst_residual": worst,
                "distinct": len(set(points.values())),
                "lossless": exact == len(names),
                "degenerate": moved == 0,
            })
    finally:
        SCALE = original
    return {"rows": tuple(rows), "chosen": original}


def parser_agreement(reference: Optional[Sequence[str]] = None
                     ) -> Dict[str, object]:
    """Agreement between the line reader and a reference list of names.

    ``reference`` is the compiler's own list of declarations, produced by
    ``lake env lean`` over a file that imports the development (see
    ``STATUS.md`` for the command).  Without one, the function reports what it
    can check on its own: that no name is claimed twice.
    """
    parsed = [d.name for d in declarations()]
    duplicates = sorted({n for n in parsed if parsed.count(n) > 1})
    if reference is None:
        return {"parsed": len(parsed), "duplicates": tuple(duplicates),
                "reference_supplied": False}
    ref = set(reference)
    got = set(parsed)
    return {
        "parsed": len(parsed),
        "reference": len(ref),
        "reference_supplied": True,
        "agreed": len(got & ref),
        "missed": tuple(sorted(ref - got)[:20]),
        "spurious": tuple(sorted(got - ref)[:20]),
        "agreement_rate": Fraction(len(got & ref), len(ref)) if ref else Fraction(0),
        "duplicates": tuple(duplicates),
    }


# ===========================================================================
#  Speaking
# ===========================================================================

def speak(name: str, neighbours: int = 3) -> Dict[str, object]:
    """Everything the machine can say about one Lean declaration.

    The address, the reading of the address, and the declarations nearest to
    it -- which is the operation "GLM speaks Lean" actually consists of.
    """
    decl = declaration(name)
    if decl is None:
        return {"found": False, "query": name}
    table = addresses("feature")
    point = table.get(decl.name)
    book = address_book()
    features = tuple(book["features"][decl.name]) if book else ()
    if point is None:
        return {"found": True, "addressed": False, "name": decl.name,
                "kind": decl.kind, "file": decl.file, "line": decl.line}
    reading = describe_address(point)
    ranked = sorted(
        ((squared_distance(point, other), other_name)
         for other_name, other in table.items() if other_name != decl.name),
        key=lambda pair: (pair[0], pair[1]))
    return {
        "found": True,
        "addressed": True,
        "name": decl.name,
        "kind": decl.kind,
        "file": decl.file,
        "line": decl.line,
        "features": features,
        "address": point,
        "norm": squared_distance(point, (0,) * 24),
        "reading": reading["reading"],
        "read_back_exact": reading["recovered"] == features,
        "sentence": sentence(reading["recovered"]),
        "neighbours": tuple({"name": n, "squared_distance": d,
                             "file": book["declarations"][n]["file"]}
                            for d, n in ranked[:neighbours]),
    }


def lean_address_report(sample: Optional[Sequence[str]] = None
                        ) -> Dict[str, object]:
    """The whole study, ready for the runtime to narrate."""
    state = cache_state()
    book = address_book()
    if book is None:
        return {"cache": state, "available": False}
    files: Dict[str, int] = {}
    kinds: Dict[str, int] = {}
    for name in book["order"]:
        meta = book["declarations"][name]
        files[meta["file"]] = files.get(meta["file"], 0) + 1
        kinds[meta["kind"]] = kinds.get(meta["kind"], 0) + 1
    chosen = list(sample) if sample else [
        "GLM.HigherLattices.BarnesWall.norm_dvd_eight",
        "GLM.Info.Layer.Visible.mono",
        "GLM.Address.address_congr",
    ]
    spoken = tuple(speak(name) for name in chosen)
    return {
        "available": True,
        "cache": state,
        "corpus": {
            "files": len(files),
            "declarations": len(book["order"]),
            "by_kind": dict(sorted(kinds.items())),
            "largest_file": max(files.items(), key=lambda kv: (kv[1], kv[0]))[0],
            "largest_file_declarations": max(files.values()),
        },
        "features": {"names": FEATURE_NAMES, "cap": CAP, "scale": book["scale"]},
        "round_trip": round_trip_report("feature"),
        "guarantee": readback_guarantee(),
        "separation": separation_report(),
        "spoken": tuple(s for s in spoken if s.get("found")),
    }
