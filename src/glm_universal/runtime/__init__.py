"""``glm_universal.runtime`` -- the interactive geometric language runtime.

Three modules turn the substrate, the carriers and the reasoning kernel into
something a person can hold a conversation with:

``parser``
    Deterministic semantic query parsing.  A fixed grammar and a fixed keyword
    table map a natural-language or symbolic string onto a typed
    :class:`~.parser.Query` -- no language model, no embedding, no sampling.
    Every classification decision is recorded on the query so it can be read
    back.
``session``
    :class:`~.session.GeometricSession`: lazily loaded registers (660 physical
    quantities, 118 chemical elements, the mathematics carriers, the lexicon,
    and a spatial register built from the MOG's own trio, sextet and frame),
    the concept index over them, the active dimensional basis, the inference
    history, and one solver per query kind.  A solver returns a
    :class:`~.session.Solution`: the reasoning chain with each step stated in
    both language and exact algebra, plus a flat mapping of falsifiable exact
    claims.
``tct_engine``
    Three Column Thinking.  Columns 1 and 2 are read off the same steps, so
    they are aligned by construction; column 3 is a generated, self-contained
    script that re-enters the package's public API in a fresh interpreter and
    asserts the claims of column 2.  A trace counts as verified only when the
    script exits 0 *and* the parent process's own key-by-key comparison of the
    script's output against column 2 finds no difference.

Scope of the verification claim
-------------------------------
Column 3 is a **same-session cross-check between two code paths** -- the
solver's and the script's -- not an independent reproduction of the
mathematics.  Both call the same ``glm_universal`` functions, so a defect in
those functions would be invisible to it.  What it does catch is the solver
mis-transcribing, mis-rounding or mis-labelling a result, and any dependence
of an answer on interpreter state, import order or cached tables, since the
script shares none of those.

Invariants, inherited unchanged
-------------------------------
Exact arithmetic (``int`` / ``fractions.Fraction``), no randomness, standard
library only -- and the same holds for every script this package generates,
which :func:`~.tct_engine.script_is_exact` checks by AST.

*Last altered 7 December 2026 (§5e round: a measurement takes the session it measures against from its caller, so no reasoning module names the runtime and the Lean development leaves its closure; studies/ITERATION_COST_STUDY.md §5l).*
"""

from __future__ import annotations

import importlib
from typing import Any

#: The three modules, in the order this package documents them.
_SUBMODULES = ("parser", "session", "tct_engine")

#: Which module each exported name is defined in.
_EXPORTS = {
    "parser": "parser", "session": "session", "tct_engine": "tct_engine",
    # parser
    "QueryError": "parser", "QueryKind": "parser", "KINDS": "parser",
    "VERBS": "parser", "DOMAIN_PRIORITY": "parser", "Query": "parser",
    "ConceptIndex": "parser", "normalise": "parser", "tokenise": "parser",
    "levenshtein": "parser", "split_analogy": "parser",
    "split_equation": "parser", "parse_query": "parser",
    # session
    "SolverError": "session", "DOMAINS": "session",
    "DEFAULT_SUBSPACE": "session", "Step": "session", "Solution": "session",
    "InferenceRecord": "session", "GeometricSession": "session",
    "spatial_objects": "session",
    # tct_engine
    "TCTError": "tct_engine", "BEGIN_MARKER": "tct_engine",
    "END_MARKER": "tct_engine", "DEFAULT_TIMEOUT_SECONDS": "tct_engine",
    "ScriptVerdict": "tct_engine", "ThreeColumnTrace": "tct_engine",
    "package_root": "tct_engine", "render_script": "tct_engine",
    "script_is_exact": "tct_engine", "build_trace": "tct_engine",
    "verify_trace": "tct_engine", "trace_to_markdown": "tct_engine",
}


def __getattr__(name: str) -> Any:
    """Load the module that defines ``name``, once, when it is first used.

    This package used to import ``parser``, ``session`` and ``tct_engine``
    eagerly, which made *importing anything under it* -- even
    :mod:`glm_universal.reasoning.lean_book`, which names no other module --
    load the whole 4,000-line session, the eleven report families and, with
    them, the Lean address book and the Lean tree.  The sign-off ledger
    follows imports, so it recorded every such module as depending on all
    429 Lean files: one Lean edit made 236 of the 272 test units stale
    (``studies/ITERATION_COST_STUDY.md`` §5a, §5l).

    The package surface is unchanged.  ``from glm_universal.runtime import
    GeometricSession`` and ``glm_universal.runtime.session`` both still work:
    the first runs this function, the second is the ordinary submodule import
    that PEP 562 leaves alone.  What changes is *when* the work happens -- a
    module that needs ``fields`` no longer pays for the session it does not
    use, and the ledger no longer records it as depending on one.
    """
    if name in _SUBMODULES:
        module = importlib.import_module(f"{__name__}.{name}")
        globals()[name] = module
        return module
    submodule = _EXPORTS.get(name)
    if submodule is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    module = importlib.import_module(f"{__name__}.{submodule}")
    value = getattr(module, name)
    globals()[name] = value
    return value


def __dir__() -> list:
    return sorted(set(__all__) | set(_SUBMODULES))

__all__ = [
    "parser", "session", "tct_engine",
    # parser
    "QueryError", "QueryKind", "KINDS", "VERBS", "DOMAIN_PRIORITY", "Query",
    "ConceptIndex", "normalise", "tokenise", "levenshtein", "split_analogy",
    "split_equation", "parse_query",
    # session
    "SolverError", "DOMAINS", "DEFAULT_SUBSPACE", "Step", "Solution",
    "InferenceRecord", "GeometricSession", "spatial_objects",
    # tct_engine
    "TCTError", "BEGIN_MARKER", "END_MARKER", "DEFAULT_TIMEOUT_SECONDS",
    "ScriptVerdict", "ThreeColumnTrace", "package_root", "render_script",
    "script_is_exact", "build_trace", "verify_trace", "trace_to_markdown",
]


#: ``ask`` lives in its own module and is exported lazily like the rest:
#: it builds a session, and this package does not import one to be imported.
_EXPORTS["ask"] = "ask"
__all__.append("ask")
