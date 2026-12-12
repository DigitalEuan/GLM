"""``glm_universal.reasoning.declared_causes`` -- why a moved answer text may
have moved, declared once.

*Created 9 December 2026 (the settling round: the same causes were typed into
five modules, and the frozen record digested the evidence censuses while each
census digested the frozen record -- a cycle in which neither could ever be
current.  The cycle is broken in ``reasoning/machine_reading_frozen.py`` and in
the two census modules; the causes are collected here, D21).*

A frozen-path comparison reports every evaluation case whose answer text moved,
with the cause it declares for that case (D13: declared before it is measured).
Four frozen paths declared the same causes -- ``frozen_path``,
``budget_guard_frozen``, ``ties_ladder_frozen`` and, through
``budget_guard_frozen``, ``hole_reports_l5_study`` -- and two earlier
comparisons kept a prefixed copy for their own mark checks
(``answering_question``, ``nearest_question_study``).  They are declared here
once:

* :data:`SHARED` -- every cause the frozen paths agree on, as it is reported;
* :data:`TREE` -- the five cases whose text is a figure the tree measures of
  itself (the Lean declaration count and what is drawn from it), the subset
  ``answering_question`` and ``nearest_question_study`` add a prefix to of
  their own;
* :func:`tree_causes` -- that subset, with the prefix kept or removed;
* :func:`merged` -- :data:`SHARED` plus the causes one module's own baseline
  needs.

A module may override an entry of :data:`SHARED` where its baseline saw the
change from a different point; the override stays in that module, beside the
baseline it explains, and this module keeps the account every baseline agrees
on.

Exactness: strings only.
"""

from __future__ import annotations

from typing import Dict, Mapping, Tuple

__all__ = ["SHARED", "TREE", "TREE_PREFIX", "merged", "tree_causes"]

#: The causes that do not depend on which baseline is compared: the tree
#: measuring itself, and the rounds whose change every baseline after them
#: saw.  Each text is reported verbatim.
SHARED: Dict[str, str] = {
    # the tree measures itself
    "report-lean": "the tree: the Lean declaration count, measured live",
    "report-retrieval": "the tree: the address-book index over the Lean "
                        "declarations",
    "report-relay": "the tree: the stack relay's strides are drawn from the "
                    "Lean declarations",
    "report-anonymous": "the tree: the anonymous register's queries are the "
                        "relay's strides",
    "report-generated": "the tree: the overlay's stored bytes, measured live",
    # the rounds after the oldest baseline
    "report-directives": "the tree: the directives register, measured live "
                         "(16 standing rules at the baseline, 22 now)",
    "report-hole-classifier": "Phase 149: the report keeps its round's text "
                              "and adds the L5 clause",
    "report-hole-ladder": "Phase 149: the report keeps its round's text and "
                          "adds the L5 clause",
    "report-hole-failures": "Phase 149: the report keeps its round's text and "
                            "adds the L5 clause",
    "tool-leech-norm-12": "Phase 220: the llvq answer cites the proof of its "
                          "count (LeechShellCount.lean's shellArr_correct) "
                          "after the figure it already gave, which is "
                          "unchanged",
    "report-capabilities": "9 December 2026: three vision probes were ported "
                           "(commit 936953a4), so the census reads 36 probes "
                           "where the baseline reads 33",
}

#: The five cases whose text is a figure the tree measures of itself.
TREE: Tuple[str, ...] = ("report-lean", "report-retrieval", "report-relay",
                         "report-anonymous", "report-generated")

#: The prefix those five causes carry in :data:`SHARED`, and which the two
#: earlier comparisons add themselves.
TREE_PREFIX: str = "the tree: "


def tree_causes(strip: bool = False) -> Dict[str, str]:
    """The five tree causes, with their prefix kept (default) or removed."""
    return {name: (SHARED[name][len(TREE_PREFIX):] if strip
                   and SHARED[name].startswith(TREE_PREFIX)
                   else SHARED[name]) for name in TREE}


def merged(specific: Mapping[str, str]) -> Dict[str, str]:
    """The shared causes, with this module's own causes and overrides."""
    out = dict(SHARED)
    out.update(specific)
    return out
