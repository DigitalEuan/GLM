from fractions import Fraction
from .pirg_core import stern_brocot_bracket, interval_contains_interior_boundary

def decide(x: Fraction, boundary: Fraction, N: int):
    """certificate(event) | certificate(not_event) | inconclusive.   Event := x < boundary.

    Soundness contract: stern_brocot_bracket returns open bounds, i.e.
    lo < x < hi strictly unless x itself is a Farey point covered exactly
    (endpoints may equal x on an exact hit). Certificates are issued only when
    bracket structure forces the answer; otherwise inconclusive.
    """
    a, b, c, d = stern_brocot_bracket(x, N)
    lo = Fraction(a, b)
    hi = Fraction(c, d) if d else None
    # exact hit: x is a Farey point inside the capped tree
    if lo == x or (hi is not None and hi == x):
        return ("cert_event" if x < boundary else "cert_not_event", (a, b, c, d))
    # strict bracket: lo < x < hi. Endpoints give strict comparisons.
    if lo == boundary:      # x > lo == boundary  -> not event
        return ("cert_not_event", (a, b, c, d))
    if hi is not None and hi == boundary:   # x < hi == boundary -> event
        return ("cert_event", (a, b, c, d))
    if hi is not None and hi < boundary:    # x < hi < boundary -> event
        return ("cert_event", (a, b, c, d))
    if lo > boundary:                       # x > lo > boundary -> not event
        return ("cert_not_event", (a, b, c, d))
    # boundary strictly inside open bracket (or bracket half-open past cap). Sound answer:
    # lo < boundary < hi does NOT decide x. But if hi is None (infinite right ray) and
    # lo > boundary impossible here -> inconclusive unless x computable exactly.
    return ("inconclusive", (a, b, c, d))
