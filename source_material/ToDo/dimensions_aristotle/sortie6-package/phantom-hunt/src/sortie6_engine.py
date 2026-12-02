#!/usr/bin/env python3
"""sortie6_engine.py -- sortie-6 shim over the sortie-4 all-exact engine.

Sortie-6 link upgrade:

  sign_bracket_cuts -> vas_cuts    (topological root isolation: Descartes'
                                    rule on Mobius-transformed polynomials;
                                    complete over tightly clustered dual
                                    root pairs that the dyadic ladder
                                    skipped -- the sortie-4 twin walls)

The fraction-free Bareiss simplex (ph_bareiss.BareissSimplex) is built,
smoke-validated against ExactSimplex (identical exact vertices, bounded
adjugate/determinant state), and available via BAREISS=1 in the
environment; the default flight keeps ExactSimplex because the sortie-6
measurements showed the Bareiss phase-1 greedy repair cycling on the
pipeline's warm-seeded LPs (a 2-cycle in the best-violation greedy) --
recorded as an honest open item, not hidden.

Both patched names are resolved as module globals inside
sortie4_engine.solve_cert_exact at call time.

No floats, no RNG, no hashing anywhere.
"""
import os
import ph_isolate
import sortie4_engine as _s4
from fractions import Fraction as _F


def _vas_cuts_full(p, lo, hi, n_ladder=None, bisect=None, cap=40):
    """sortie-6 cut generator: isolate roots on the FULL half-line [lo, oo).

    The sortie-4 ladder cut only inside [lo, Vmax] -- but the arbiter counts
    distinct roots on ALL of (0, oo) / (T_p, oo), and candidates can sprout
    roots beyond Vmax where no cut row could ever reach them.  Vincent
    isolation is native to the unbounded half-line, so the sortie-6 cutter
    simply ignores the grid cap (the far-field rows already normalise large
    t; cut rows beyond Vmax are ordinary LP rows)."""
    return ph_isolate.vas_cuts(p, lo, None, cap=cap)


_s4.sign_bracket_cuts = _vas_cuts_full

if os.environ.get("BAREISS") == "1":
    import ph_bareiss
    _s4.ExactSimplex = ph_bareiss.BareissSimplex

solve_cert_exact = _s4.solve_cert_exact
certify_structured_lenient = _s4.certify_structured_lenient
