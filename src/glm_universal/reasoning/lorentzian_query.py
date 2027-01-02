"""``glm_universal.reasoning.lorentzian_query`` -- a small read-only query over
the Lorentzian tie certificates and deep-hole evidence figures.

*Created 30 December 2026 (T21: the follow-up from the ``lorentzian-rest``
brainstorm, recorded in ``WORK.yaml`` item ``lorentzian-rest``).*

What it reads
-------------
Two query shapes, both read-only:

* ``address NAME`` -- take the feature vector of the named declaration from
  ``lean_address.feature_table`` at the raw Leech scale
  (``lean_address.SCALE`` times each coordinate) and report the Leech-level
  tie certificate of ``lorentzian_holes.address_tie_certificate``: whether
  the address has a unique nearest Leech point or a tie, the tie size, the
  raw and true squared distances, the exact Lorentzian score, and the checks
  on the tied roots and the lift.  A tie class above the listing cap is
  reported as a tie and is never truncated.
* ``type ROOT_SYSTEM`` -- report the evidence figures of one deep-hole type
  from ``lorentzian_holes.type_evidence``: the components, rank, Coxeter
  number, vertex and root counts, weight ``W = k h``, dispersion ``D = 2 W``
  and norm ``-2 W^2`` at covering radius squared 2.  The spellings
  ``deep-hole`` and ``hole`` are accepted too.

Nothing here writes a file, changes a rule or takes a measurement.  The
command line is ``PYTHONPATH=src python3 -m
glm_universal.reasoning.lorentzian_query address NAME`` and the same with
``type ROOT_SYSTEM``; it prints the answer and returns 0, or prints the
refusal and returns 1.

Exactness
---------
``Fraction``, ``int`` and strings only (D7).
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, Optional, Sequence, Tuple

from . import lean_address as la
from . import lorentzian_holes as lh

__all__ = [
    "QUERY_SHAPES", "address_query", "type_query", "query", "main",
]

F = Fraction

#: The query shapes the surface accepts.
QUERY_SHAPES: Tuple[str, ...] = ("address NAME", "type ROOT_SYSTEM")


def address_query(address: str, cap: int = 4096) -> Dict[str, object]:
    """The Leech-level tie certificate of one named address declaration."""
    if not isinstance(address, str) or not address.strip():
        raise ValueError("lorentz query: no address name was given")
    name = address.strip()
    table = la.feature_table()
    if name not in table:
        raise ValueError(f"lorentz query: {name!r} is not an address "
                         "declaration in the feature table")
    vector = tuple(F(v * la.SCALE) for v in table[name])
    certificate = lh.address_tie_certificate(vector, cap=cap)
    certificate.update(kind="address", address=name, scale=la.SCALE,
                       vector=vector)
    return certificate


def type_query(root_system: str) -> Dict[str, object]:
    """The evidence figures of one deep-hole type."""
    if not isinstance(root_system, str) or not root_system.strip():
        raise ValueError("lorentz query: no deep-hole type was given")
    figures = lh.type_evidence(root_system.strip())
    figures["kind"] = "type"
    return figures


def _address_text(figures: Dict[str, object]) -> str:
    if figures["status"] == "unique":
        body = (f"unique nearest Leech point at distance squared "
                f"{figures['distance2']} (raw {figures['distance2_raw']}); "
                f"Lorentzian score {figures['score']}; lift null: "
                f"{figures['lift_null']}")
    else:
        body = (f"tied between {figures['size']} nearest Leech points at "
                f"distance squared {figures['distance2']} (raw "
                f"{figures['distance2_raw']}); common Lorentzian score "
                f"{figures['score']}")
        if figures["listed"]:
            body += (f"; equal scores: {figures['equal_scores']}; score "
                     f"matches distance: {figures['score_matches_distance']}; "
                     f"tied roots norm 2: {figures['roots_norm_two']}")
        else:
            body += "; the tie class is above the listing cap"
        body += f"; lift null: {figures['lift_null']}"
    return f"address {figures['address']}: {body}"


def _type_text(figures: Dict[str, object]) -> str:
    return (f"deep-hole type {figures['type']}: "
            f"{figures['component_count']} component(s), Coxeter number "
            f"{figures['coxeter_number']}, {figures['vertices']} vertices, "
            f"{figures['roots']} roots; weight W = {figures['weight']}, "
            f"dispersion D = {figures['dispersion']}, norm -W D = "
            f"{figures['norm']}; covering radius squared "
            f"{figures['covering_radius2']}")


def query(text: str) -> Tuple[bool, str, Dict[str, object]]:
    """Answer one query string: ``(ok, text, figures)``.

    A malformed query or an unknown name is refused with a short message
    and empty figures, never a guessed answer.
    """
    raw = (text or "").strip()
    if not raw:
        return (False, "lorentz query: write 'address NAME' or "
                "'type ROOT_SYSTEM'", {})
    head, _sep, rest = raw.partition(" ")
    kind = head.lower()
    argument = rest.strip()
    if kind == "address":
        try:
            figures = address_query(argument)
        except ValueError as exc:
            return False, str(exc), {}
        return True, _address_text(figures), figures
    if kind in ("type", "hole", "deep-hole"):
        try:
            figures = type_query(argument)
        except ValueError as exc:
            return False, str(exc), {}
        return True, _type_text(figures), figures
    return (False, f"lorentz query: {raw!r} is not a query; write "
            "'address NAME' or 'type ROOT_SYSTEM'", {})


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Print the answer to one query; return 0 on an answer, 1 on refusal."""
    import sys
    args = list(sys.argv[1:] if argv is None else argv)
    ok, text, _figures = query(" ".join(args))
    print(text)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
