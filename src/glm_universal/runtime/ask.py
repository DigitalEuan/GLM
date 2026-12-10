"""``glm_universal.runtime.ask`` -- one query, one throwaway session.

``glm_universal.runtime.ask`` used to be defined in the package's
``__init__``, which meant the package imported the session (and the
``tct_engine``) to be imported at all.  It is a *convenience*: it builds a
session, asks one question and traces the answer.  Naming a session is
therefore the whole of what it does, and it belongs beside the session rather
than in the package's front door -- the front door now loads it on first use
(``glm_universal.runtime.__getattr__``).

That is not tidiness.  The sign-off ledger follows imports, and a module that
builds a session carries the runtime's eleven report families, the Lean
address book and the Lean tree with it: §5e, measured in
``studies/ITERATION_COST_STUDY.md`` §5l.  ``reasoning/coordinate_order.py``
imports ``glm_universal.runtime.fields``, which imports this package, which
used to import the session -- so a measurement of a *field surface* carried
all 429 Lean files.

*Created 7 December 2026 (the §5e round: ``ask`` moved out of the package's*
``__init__`` *so importing the package names no session, and the Lean
development leaves the closure of every module that uses a field surface).*
"""

from __future__ import annotations

__all__ = ["ask"]


def ask(text: str, domain: str = None, verify: bool = False):
    """One-shot convenience: parse, solve and trace a single query.

    Builds a throwaway :class:`~.session.GeometricSession`, so it pays the
    register load every call.  For more than one query, hold a session.

    Parameters
    ----------
    text
        The query.
    domain
        Optional domain hint.
    verify
        Whether to run column 3 in a subprocess before returning.

    Returns
    -------
    ThreeColumnTrace
    """
    from .session import GeometricSession
    from .tct_engine import build_trace, verify_trace
    sess = GeometricSession()
    solution = sess.ask(text, domain)
    trace = build_trace(solution)
    return verify_trace(trace) if verify else trace
