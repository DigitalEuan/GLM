"""``glm_universal.reasoning.cohn_elkies`` -- an exact audit of the phantom-hunt
certificate folder of the supplied ``dimensions_aristotle`` item (Phase 406,
``studies/DIMENSIONS_CERTIFICATE_STUDY.md``).

The folder ``source_material/ToDo/dimensions_aristotle/phantom-hunt-certrep/``
holds a certificate-reproduction sequence for the Cohn-Elkies linear-programming
bounds: five stored certificates (``certs/d1_cert.json`` ... ``d8_cert.json``),
each a structured admissible function in exact rationals.  This module **reads
the stored certificates read-only and checks them with its own exact engine** --
integers and :class:`fractions.Fraction` only (D7), no float and no numerical
library.

What is checked for a certificate in dimension ``d`` (``alpha = d/2 - 1``):

* ``U_monomial`` equals ``from_laguerre(U_laguerre, alpha)`` and
  ``V_monomial`` equals the alternating transform
  ``from_laguerre([(-1)^j a_j], alpha)``;
* ``U(0) = 1`` and ``V(0) = V0 > 0``;
* ``U(t) = -(t - T_p)^2 G(t)`` with an exact double root at the rational
  ``T_p`` (multiplicity 2, negative Taylor coefficient) and ``G > 0`` on
  ``[T_p, oo)`` by a Sturm root count;
* each rational ``omega`` is an exact double root of ``V`` and the quotient
  ``W = V / prod (t - omega)^2`` has ``W(0) > 0``, ``lc(W) > 0`` and no distinct
  root in ``(0, oo)`` (so ``V >= 0`` on ``[0, oo)``);
* the exact bound square is ``bound_square_exact = beta^d / V(0)^2`` and the
  stored 40-digit decimal is the nearest 40-place decimal to its square root
  in exact integer arithmetic.

The parity law is checked on the stored certificates: ``lc(V) / lc(U) =
(-1)^m`` and ``lc(U) = -lc(G)``, with every certified degree ``m`` odd.  The
E8 shell counts ``240, 2160, 6720, 17520, 30240, 60480`` at ``|x|^2 = 2..12``
are obtained by direct enumeration of the lattice vectors and compared with
``240 sigma_3(n)`` and with the stored ``gateC_poisson.log``.

Two readings of the folder are recorded as findings, not hidden:

* the folder's own unused ``ph_core.certify_dual_halfline`` requires
  ``W(T_q) < 0`` (the opposite of the Cohn-Elkies condition ``fhat >= 0``, that
  is ``V >= 0``); it refuses every stored certificate.  The pipeline certifies
  with ``ph_lp.certify_structured`` (``W > 0``), and the audit uses that sign;
* the float LP search and the 40-digit Poisson check are not taken: the first
  needs numpy/scipy and float, the second needs mpmath, and D7 keeps a float
  off a result path.

The marks M1-M6 are declared here, before the certificates are read.

*Created 20 December 2026 (Phase 406: the D23 folder read of
``dimensions_aristotle/phantom-hunt-certrep/``; marks M1-M6 and the exact
certificate audit, reached by ``tool cohn elkies``).*
"""

from __future__ import annotations

import json
import re
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .. import constants as C

__all__ = [
    "DIMS",
    "MARKS",
    "ACHIEVED_CENTRE_SQUARE",
    "certificates_dir",
    "load_certificate",
    "laguerre_coeffs",
    "from_laguerre",
    "to_laguerre",
    "count_roots_open",
    "multiplicity",
    "certify_positive_halfline",
    "certify_u",
    "certify_v",
    "folder_dual_rule",
    "verify_certificate",
    "sigma3",
    "e8_shells",
    "engine_self_tests",
    "audit",
]

#: The five certified dimensions of the folder.
DIMS: Tuple[int, ...] = (1, 2, 3, 4, 8)

#: The marks, declared before the certificates are read (D13).
MARKS: Tuple[str, ...] = ("M1", "M2", "M3", "M4", "M5", "M6")

#: The square of the achieved centre density for each certified dimension, in
#: exact rationals (d=1: 1/2; d=2: 1/(2 sqrt 3); d=3: 1/(4 sqrt 2);
#: d=4: 1/8; d=8: 1/16).  Used for the exact tripwire: the certified bound
#: square must strictly exceed it.
ACHIEVED_CENTRE_SQUARE: Dict[int, Fraction] = {
    1: Fraction(1, 4),
    2: Fraction(1, 12),
    3: Fraction(1, 32),
    4: Fraction(1, 64),
    8: Fraction(1, 256),
}


# ---------------------------------------------------------------------------
#  The folder and the stored certificates
# ---------------------------------------------------------------------------

def certificates_dir():
    """The supplied certificate folder, read-only."""
    return C.source_material_item(C.PHANTOM_HUNT_ITEM)


def load_certificate(d: int) -> Dict[str, Any]:
    """Read one stored certificate JSON (read-only; the supplied bytes stay)."""
    path = certificates_dir() / "certs" / f"d{d}_cert.json"
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
#  Exact polynomial ring over Q (ascending coefficient lists)
# ---------------------------------------------------------------------------

def _trim(p: Sequence[Fraction]) -> List[Fraction]:
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return q


def padd(p, q):
    n = max(len(p), len(q))
    return _trim([(p[i] if i < len(p) else Fraction(0))
                  + (q[i] if i < len(q) else Fraction(0)) for i in range(n)])


def pneg(p):
    return [-c for c in p]


def psub(p, q):
    return padd(p, pneg(q))


def pmul(p, q):
    if not p or not q:
        return []
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            out[i + j] += a * b
    return _trim(out)


def pscale(p, c):
    return [c * a for a in p]


def pderiv(p):
    return _trim([i * p[i] for i in range(1, len(p))])


def peval(p, x):
    """Horner at rational ``x``."""
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def pp_primitive(p):
    """A proportional rational polynomial with coprime integer coefficients."""
    p = _trim(p)
    if not p:
        return p
    num_g = 0
    den_l = 1
    for c in p:
        if c != 0:
            num_g = gcd_int(num_g, abs(c.numerator))
            den_l = den_l * c.denominator // gcd_int(den_l, c.denominator)
    if num_g == 0:
        return p
    return pscale(p, Fraction(den_l, num_g))


def gcd_int(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return abs(a)


def pdivmod(p, q):
    p = _trim(list(p))
    q = _trim(list(q))
    if not q:
        raise ZeroDivisionError("polynomial division by zero")
    if not p:
        return [], []
    quot = [Fraction(0)] * (len(p) - len(q) + 1)
    rem = list(p)
    lcv = q[-1]
    while True:
        rem = _trim(rem)
        if not rem or len(rem) < len(q):
            break
        shift = len(rem) - len(q)
        c = rem[-1] / lcv
        quot[shift] = c
        for i in range(len(q)):
            rem[shift + i] -= c * q[i]
    return _trim(quot), _trim(rem)


def pdivexact(p, q):
    quot, rem = pdivmod(p, q)
    if rem:
        raise ValueError("polynomial division is not exact")
    return quot


def pgcd(p, q):
    p = _trim(list(p))
    q = _trim(list(q))
    while q:
        _, r = pdivmod(p, q)
        p, q = q, r
    if not p:
        return []
    lc = p[-1]
    return [c / lc for c in p]


def psqfree(p):
    d = pderiv(p)
    g = pgcd(p, d)
    if not g:
        return p
    return pdivmod(p, g)[0]


# ---------------------------------------------------------------------------
#  Laguerre basis
# ---------------------------------------------------------------------------

def laguerre_coeffs(j: int, alpha: Fraction) -> List[Fraction]:
    """Ascending rational coefficients of ``L_j^(alpha)(t)``."""
    out: List[Fraction] = []
    for i in range(j + 1):
        m = j - i
        c = Fraction(1)
        for k in range(m):
            c *= Fraction(j) + alpha - Fraction(k)
        for k in range(1, m + 1):
            c /= Fraction(k)
        fact_i = 1
        for k in range(1, i + 1):
            fact_i *= k
        out.append(c * Fraction((-1) ** i, fact_i))
    return _trim(out)


def from_laguerre(a: Sequence[Fraction], alpha: Fraction) -> List[Fraction]:
    """``sum_j a_j L_j^(alpha)(t)`` as ascending monomial coefficients."""
    acc: List[Fraction] = []
    for j, aj in enumerate(a):
        if aj == 0:
            continue
        acc = padd(acc, pscale(laguerre_coeffs(j, alpha), aj))
    return acc


def to_laguerre(u: Sequence[Fraction], alpha: Fraction) -> List[Fraction]:
    """Monomial coefficients to Laguerre coefficients (exact triangular solve)."""
    m = len(u) - 1
    rows = [laguerre_coeffs(j, alpha) for j in range(m + 1)]
    a = [Fraction(0)] * (m + 1)
    rem = list(u) + [Fraction(0)] * max(0, m + 1 - len(u))
    for j in range(m, -1, -1):
        aj = rem[j] / rows[j][j]
        a[j] = aj
        if aj != 0:
            rem = psub(rem, pscale(rows[j], aj))
    if any(c != 0 for c in rem):
        raise ValueError("to_laguerre mismatch")
    return a


# ---------------------------------------------------------------------------
#  Exact Sturm engine and multiplicity audit
# ---------------------------------------------------------------------------

def _sturm_chain(p: Sequence[Fraction]) -> List[List[Fraction]]:
    p = pp_primitive(psqfree(p))
    chain = [p, pp_primitive(pderiv(p))]
    while True:
        _, r = pdivmod(chain[-2], chain[-1])
        r = _trim(r)
        if not r:
            break
        chain.append(pp_primitive(pneg(r)))
        if len(chain) > 300:
            raise RuntimeError("sturm chain runaway")
    return chain


def _signs_at(chain, x: Fraction) -> List[int]:
    out = []
    for p in chain:
        v = peval(p, x)
        if v != 0:
            out.append(1 if v > 0 else -1)
    return out


def _variations(sig: Sequence[int]) -> int:
    v = 0
    last = None
    for s in sig:
        if last is not None and s != last:
            v += 1
        last = s
    return v


def _signs_at_inf(chain) -> List[int]:
    out = []
    for p in chain:
        p = _trim(p)
        if p:
            out.append(1 if p[-1] > 0 else -1)
    return out


def count_roots_open(p: Sequence[Fraction], lo: Fraction,
                     hi: Optional[Fraction] = None) -> int:
    """Count distinct real roots of ``p`` in ``(lo, hi)``; ``hi=None`` is +oo.

    Requires ``p(lo) != 0`` (and ``p(hi) != 0`` when given).
    """
    chain = _sturm_chain(p)
    va = _variations(_signs_at(chain, lo))
    vb = (_variations(_signs_at_inf(chain)) if hi is None
          else _variations(_signs_at(chain, hi)))
    return va - vb


def multiplicity(p: Sequence[Fraction], xi: Fraction) -> Tuple[int, Fraction]:
    """Exact multiplicity of ``xi`` in ``p`` and the sign of the remainder."""
    rem = _trim(list(p))
    lin = [Fraction(-xi), Fraction(1)]
    mult = 0
    while True:
        q, r = pdivmod(rem, lin)
        if _trim(r):
            break
        rem = q
        mult += 1
        if mult > 200:
            raise RuntimeError("multiplicity runaway")
    tay = peval(rem, xi) if _trim(rem) else Fraction(0)
    return mult, tay


def certify_positive_halfline(g: Sequence[Fraction], T: Fraction) -> bool:
    """``G(t) > 0`` for all ``t >= T`` (rational ``T``): ``G(T) > 0`` and no
    distinct root of ``G`` in ``(T, oo)``."""
    g = _trim(list(g))
    if not g:
        return False
    if peval(g, T) <= 0:
        return False
    return count_roots_open(g, T) == 0


# ---------------------------------------------------------------------------
#  The structured certificate checks (the sign convention of ph_lp)
# ---------------------------------------------------------------------------

def certify_u(u: Sequence[Fraction], T_p: Fraction, kappa: int = 2) -> bool:
    """The primal side: ``U(0) = 1``, an exact ``kappa``-fold contact at
    ``T_p`` from below, and ``G = -U/(t - T_p)^2`` positive on ``[T_p, oo)``."""
    u = _trim(list(u))
    if not u or peval(u, Fraction(0)) != 1:
        return False
    if kappa != 2:
        return False
    mult, tay = multiplicity(u, T_p)
    if mult != 2 or tay >= 0:
        return False
    sq = pmul([-T_p, Fraction(1)], [-T_p, Fraction(1)])
    try:
        g = pdivexact(pneg(u), sq)
    except ValueError:
        return False
    if not g or g[-1] <= 0:
        return False
    return certify_positive_halfline(g, T_p)


def certify_v(v: Sequence[Fraction], omegas: Sequence[Fraction]) -> bool:
    """The dual side (``fhat >= 0``, that is ``V >= 0`` on ``[0, oo)``): every
    ``omega`` is an exact double root, and ``W = V / prod (t - omega)^2`` has
    ``W(0) > 0``, positive leading coefficient and no distinct root in
    ``(0, oo)``."""
    v = _trim(list(v))
    if not v:
        return False
    w = list(v)
    for om in omegas:
        sq = pmul([-om, Fraction(1)], [-om, Fraction(1)])
        try:
            w = pdivexact(w, sq)
        except ValueError:
            return False
        if multiplicity(v, om)[0] != 2:
            return False
    w = _trim(w)
    if not w:
        return False
    if peval(w, Fraction(0)) <= 0 or w[-1] <= 0:
        return False
    return count_roots_open(w, Fraction(0)) == 0


def folder_dual_rule(v: Sequence[Fraction], T_q: Fraction) -> bool:
    """The rule of the folder's unused ``ph_core.certify_dual_halfline``.

    It requires ``W(T_q) < 0`` after dividing by ``(t - T_q)^2`` -- the
    opposite of the Cohn-Elkies condition ``fhat >= 0`` (``V >= 0``) that the
    pipeline actually certifies with (``ph_lp.certify_structured``).  Kept to
    record that the folder's own helper refuses every stored certificate.
    """
    v = _trim(list(v))
    if not v:
        return False
    sq = pmul([-T_q, Fraction(1)], [-T_q, Fraction(1)])
    try:
        w = pdivexact(v, sq)
    except ValueError:
        return False
    if not w or peval(w, T_q) >= 0:
        return False
    return count_roots_open(w, T_q) == 0


# ---------------------------------------------------------------------------
#  One stored certificate
# ---------------------------------------------------------------------------

def verify_certificate(cert: Mapping[str, Any]) -> Dict[str, Any]:
    """Check every exact condition of one stored certificate.

    Returns a dictionary with the check flags, the degree, the exact bound
    square and the stored decimal; ``ok`` is the conjunction of the checks.
    """
    d = int(cert["d"])
    beta = Fraction(cert["beta"])
    T_p = Fraction(cert["T_p"])
    m = int(cert["m"])
    kappa = int(cert["kappa"])
    omegas = [Fraction(s) for s in cert["omegas"]]
    a = [Fraction(s) for s in cert["U_laguerre"]]
    U = [Fraction(s) for s in cert["U_monomial"]]
    V = [Fraction(s) for s in cert["V_monomial"]]
    V0 = Fraction(cert["V0"])
    B = Fraction(cert["bound_square_exact"])
    dec_str = str(cert["bound_decimal_40"])
    D = Fraction(dec_str)
    alpha = Fraction(d, 2) - 1

    checks: Dict[str, bool] = {}
    checks["laguerre_U"] = from_laguerre(a, alpha) == U
    checks["laguerre_V"] = from_laguerre(
        [Fraction((-1) ** j) * aj for j, aj in enumerate(a)], alpha) == V
    checks["U0_is_one"] = peval(U, Fraction(0)) == 1
    checks["V0_positive"] = peval(V, Fraction(0)) == V0 and V0 > 0
    checks["u_structured"] = kappa == 2 and certify_u(U, T_p, kappa)
    checks["v_structured"] = certify_v(V, omegas)
    checks["bound_square"] = (beta ** d) / (V0 ** 2) == B
    # the nearest 40-place decimal to sqrt(B): D is within half a unit in the
    # last place of the stored decimal string, in exact rationals.
    places = len(dec_str.split(".")[1]) if "." in dec_str else 0
    half = Fraction(1, 2 * 10 ** places)
    checks["decimal_nearest"] = (D - half) ** 2 < B < (D + half) ** 2
    # leading-coefficient identities of the parity law
    lc_u = U[-1]
    lc_v = V[-1]
    checks["lc_ratio"] = lc_v == Fraction((-1) ** m) * lc_u
    checks["lc_sign_parity"] = lc_u < 0 and lc_v > 0 and m % 2 == 1

    return {
        "d": d, "m": m, "beta": str(beta), "T_p": str(T_p),
        "omegas": [str(o) for o in omegas],
        "bound_decimal_40": dec_str,
        "bound_square": str(B),
        "V0": str(V0),
        "checks": checks,
        "ok": all(checks.values()),
    }


# ---------------------------------------------------------------------------
#  E8 shells by direct enumeration
# ---------------------------------------------------------------------------

def sigma3(n: int) -> int:
    """``sigma_3(n) = sum_{d | n} d^3``."""
    tot = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            tot += d ** 3
            if d != n // d:
                tot += (n // d) ** 3
        d += 1
    return tot


def e8_shells(nmax: int = 6) -> Dict[int, int]:
    """Direct enumeration of the E8 lattice vectors with ``0 < |x|^2 <= 2 nmax``.

    ``E8 = {x in Z^8 or Z^8 + (1/2)^8 : sum x_i even}``; returns ``{2n: count}``.
    """
    bound = 2 * nmax
    out = {2 * n: 0 for n in range(1, nmax + 1)}

    # integer part: x in Z^8 with even coordinate sum
    def rec_int(i: int, sq: int, par: int) -> None:
        if i == 8:
            if par == 0 and sq > 0:
                out[sq] += 1
            return
        room = bound - sq
        r = isqrt(room)
        for v in range(-r, r + 1):
            rec_int(i + 1, sq + v * v, (par + v) & 1)

    rec_int(0, 0, 0)

    # half part: x_i = (2 z_i + 1)/2, |x|^2 = sum(z_i^2 + z_i) + 2, and
    # sum x_i even <=> sum z_i even.
    def rec_half(i: int, s: int, par: int) -> None:
        if i == 8:
            lam = s + 2
            if lam <= bound and par == 0:
                out[lam] += 1
            return
        room = bound - 2 - s
        max_z = (isqrt(1 + 4 * room) - 1) // 2
        for z in range(-max_z - 1, max_z + 1):
            t = z * z + z
            if t <= room:
                rec_half(i + 1, s + t, (par + z) & 1)

    rec_half(0, 0, 0)
    return out


def _gate_c_log_shells() -> Optional[Dict[int, int]]:
    """Read the shell counts the folder's gateC log records (if present)."""
    path = certificates_dir() / "logs" / "gateC_poisson.log"
    if not path.is_file():
        return None
    out: Dict[int, int] = {}
    pattern = re.compile(r"\|\s*x\s*\|\^2 = (\d+):\s*enumerated\s+(\d+)")
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            m = pattern.search(line)
            if m:
                out[int(m.group(1))] = int(m.group(2))
    return out or None


# ---------------------------------------------------------------------------
#  The folder's own exact-engine self-tests, rebuilt (Gate 0 and Gate D)
# ---------------------------------------------------------------------------

def engine_self_tests() -> Dict[str, bool]:
    """The five Gate 0 and seven Gate D self-tests rebuilt in exact arithmetic."""
    t: Dict[str, bool] = {}
    # Gate 0
    t["G0.1"] = (laguerre_coeffs(1, Fraction(3)) == [Fraction(4), Fraction(-1)]
                 and laguerre_coeffs(2, Fraction(3))
                 == [Fraction(10), Fraction(-5), Fraction(1, 2)]
                 and laguerre_coeffs(1, Fraction(-1, 2))
                 == [Fraction(1, 2), Fraction(-1)])
    u = [Fraction(7 * k + 3, k + 5) for k in range(12)]
    t["G0.2"] = all(from_laguerre(to_laguerre(u, al), al) == u
                    for al in (Fraction(1, 2), Fraction(3), Fraction(11)))
    p = [Fraction(-6), Fraction(11), Fraction(-6), Fraction(1)]
    t["G0.3"] = (count_roots_open(p, Fraction(0), Fraction(10)) == 3
                 and count_roots_open(p, Fraction(3, 2), Fraction(5, 2)) == 1
                 and count_roots_open(p, Fraction(4)) == 0
                 and count_roots_open(p, Fraction(0), Fraction(5)) == 3)
    q = pmul(pmul([Fraction(-3), Fraction(1)], [Fraction(-3), Fraction(1)]),
             [Fraction(-5), Fraction(1)])
    t["G0.4"] = (multiplicity(q, Fraction(3)) == (2, Fraction(-2))
                 and multiplicity(q, Fraction(5))[0] == 1)
    g1 = padd(pmul([Fraction(-3), Fraction(1)], [Fraction(-3), Fraction(1)]),
              [Fraction(1)])
    t["G0.5"] = (certify_positive_halfline(g1, Fraction(3))
                 and not certify_positive_halfline(
                     [Fraction(5), Fraction(-1)], Fraction(3)))
    # Gate D (the certifier self-tests: even-multiplicity admission)
    lin4 = [Fraction(-4), Fraction(1)]
    sq4 = pmul(lin4, lin4)
    U1 = pmul(sq4, [Fraction(-1), Fraction(-1)])
    m1, tay1 = multiplicity(U1, Fraction(4))
    t["GD.1"] = m1 == 2 and tay1 < 0
    U2 = pmul(sq4, [Fraction(1), Fraction(1)])
    m2, tay2 = multiplicity(U2, Fraction(4))
    t["GD.2"] = m2 == 2 and tay2 > 0
    U3 = pmul([Fraction(-4), Fraction(1)], [Fraction(-7), Fraction(-1)])
    t["GD.3"] = multiplicity(U3, Fraction(4))[0] == 1
    T1 = padd(pmul([Fraction(0), Fraction(1)], [Fraction(0), Fraction(1)]),
              [Fraction(1)])
    sq2 = pmul([Fraction(-2), Fraction(1)], [Fraction(-2), Fraction(1)])
    V4 = pmul(sq2, T1)
    W4, rem4 = pdivmod(V4, sq2)
    t["GD.4"] = ((not rem4) and peval(W4, Fraction(0)) == 1
                 and count_roots_open(W4, Fraction(0)) == 0)
    V5 = pmul([Fraction(-2), Fraction(1)], T1)
    _, rem5 = pdivmod(V5, sq2)
    t["GD.5"] = bool(rem5)
    V6 = pmul(sq2, [Fraction(-4), Fraction(1)])
    W6, rem6 = pdivmod(V6, sq2)
    t["GD.6"] = (not rem6) and count_roots_open(W6, Fraction(0)) == 1
    t["GD.7"] = not certify_positive_halfline([Fraction(5), Fraction(-1)],
                                              Fraction(3))
    return t


# ---------------------------------------------------------------------------
#  Controls
# ---------------------------------------------------------------------------

def _perturbed(cert: Mapping[str, Any]) -> Dict[str, Dict[str, bool]]:
    """Four perturbations of one stored certificate; each must be refused."""
    out: Dict[str, Dict[str, bool]] = {}
    d = int(cert["d"])
    omegas = [Fraction(s) for s in cert["omegas"]]

    changed_T = dict(cert)
    changed_T["T_p"] = str(Fraction(cert["T_p"]) + 1)
    out["changed_T_p"] = {"refused": not verify_certificate(changed_T)["ok"]}

    changed_omega = dict(cert)
    changed_omega["omegas"] = [str(omegas[0] + 1)]
    out["changed_omega"] = {"refused": not verify_certificate(changed_omega)["ok"]}

    negated_V = dict(cert)
    negated_V["V_monomial"] = [str(-Fraction(s)) for s in cert["V_monomial"]]
    out["negated_V"] = {"refused": not verify_certificate(negated_V)["ok"]}

    V = [Fraction(s) for s in cert["V_monomial"]]
    sq = pmul([-omegas[0], Fraction(1)], [-omegas[0], Fraction(1)])
    W = pdivexact(V, sq)
    dropped = dict(cert)
    dropped["V_monomial"] = [str(c) for c in W]
    out["dropped_double_factor"] = {"refused": not verify_certificate(dropped)["ok"]}
    return out


def _synthetic_controls() -> Dict[str, bool]:
    """A tiny good case is accepted and a tiny broken case is refused."""
    sq4 = pmul([Fraction(-4), Fraction(1)], [Fraction(-4), Fraction(1)])
    # good: U = -(t-4)^2 (t - 1/16), U(0) = 1, G = t - 1/16 > 0 on [4, oo)
    good_u = pmul(sq4, [Fraction(1, 16), Fraction(-1)])
    # bad: same U(0) = 1 and a double root, but touching from above
    bad_u = pscale(sq4, Fraction(1, 16))
    sq2 = pmul([Fraction(-2), Fraction(1)], [Fraction(-2), Fraction(1)])
    good_v = pmul(sq2, [Fraction(1), Fraction(0), Fraction(1)])   # (t-2)^2(t^2+1)
    bad_v = pmul(sq2, [Fraction(-4), Fraction(1)])           # (t-2)^2 (t-4)
    return {
        "good_u_accepted": certify_u(good_u, Fraction(4)),
        "bad_u_refused": not certify_u(bad_u, Fraction(4)),
        "good_v_accepted": certify_v(good_v, [Fraction(2)]),
        "bad_v_refused": not certify_v(bad_v, [Fraction(2)]),
    }


# ---------------------------------------------------------------------------
#  The audit, with marks M1-M6 declared before the figures
# ---------------------------------------------------------------------------

@lru_cache(maxsize=1)
def audit() -> Dict[str, Any]:
    """Run the exact audit of the five stored certificates and the controls."""
    certs = {d: load_certificate(d) for d in DIMS}
    verified = {d: verify_certificate(certs[d]) for d in DIMS}

    # parity: the leading-coefficient identity and the degree parity
    degrees = {d: verified[d]["m"] for d in DIMS}
    parity_identity = all(verified[d]["checks"]["lc_ratio"] for d in DIMS)
    all_odd = all(m % 2 == 1 for m in degrees.values())

    # E8 shells by direct enumeration against 240 sigma_3(n) and the stored log
    shells = e8_shells(6)
    formula = {2 * n: 240 * sigma3(n) for n in range(1, 7)}
    log_shells = _gate_c_log_shells()
    e8 = {
        "nmax": 6,
        "shells": {str(k): v for k, v in sorted(shells.items())},
        "formula": {str(k): v for k, v in sorted(formula.items())},
        "match": shells == formula,
        "log_match": log_shells == shells,
        "log": ({str(k): v for k, v in sorted(log_shells.items())}
                if log_shells else None),
    }

    # exact tripwire against the achieved centre density
    tripwire = {str(d): Fraction(verified[d]["bound_square"])
                > ACHIEVED_CENTRE_SQUARE[d] for d in DIMS}

    # controls
    perturbations = _perturbed(certs[2])
    synthetic = _synthetic_controls()
    folder_dual = {str(d): folder_dual_rule(
        [Fraction(s) for s in certs[d]["V_monomial"]],
        Fraction(certs[d]["omegas"][0])) for d in DIMS}
    controls = {
        "perturbations": perturbations,
        "perturbations_refused": all(v["refused"] for v in perturbations.values()),
        "synthetic": synthetic,
        "synthetic_ok": all(synthetic.values()),
        "folder_dual_helper_refuses": not any(folder_dual.values()),
        "folder_dual_accepts": {k: bool(v) for k, v in folder_dual.items()},
    }

    engines = engine_self_tests()

    met = {
        "M1": all(engines.values()),
        "M2": all(verified[d]["ok"] for d in DIMS),
        "M3": parity_identity and all_odd,
        "M4": e8["match"] and e8["log_match"],
        "M5": (controls["perturbations_refused"] and controls["synthetic_ok"]
               and controls["folder_dual_helper_refuses"]),
        "M6": all(tripwire.values()),
    }
    missed = [name for name in MARKS if not met[name]]
    return {
        "dims": list(DIMS),
        "certificates": verified,
        "degrees": {str(d): degrees[d] for d in DIMS},
        "parity": {"identity_all": parity_identity, "all_odd": all_odd},
        "e8": e8,
        "tripwire": tripwire,
        "controls": controls,
        "engine_self_tests": engines,
        "marks": {
            "declared": list(MARKS),
            "met": [k for k in MARKS if met[k]],
            "missed": missed,
            "met_count": len(MARKS) - len(missed),
            "count": len(MARKS),
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=1, sort_keys=True, default=str))
