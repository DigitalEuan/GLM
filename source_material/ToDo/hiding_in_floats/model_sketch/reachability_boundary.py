"""
reachability_boundary.py
Exact rational runtime mirror of GLM.Boundary (RequestProject/GLM/Boundary.lean).
Adheres to GLM Directives: pure standard library, Fraction only, zero floats.
Date: 2026-12-08
"""
from dataclasses import dataclass
from fractions import Fraction
from typing import Callable, Optional, Tuple


@dataclass(frozen=True)
class TickResult:
    tick: int
    val: Optional[Fraction]
    bound: Optional[Fraction]
    status: str          # "CERTIFIED" or "REFUSED"
    refusal_reason: str  # "" or named refusal (e.g., "NO_CERTIFICATE")
    lean_theorem: str


class TickProcess:
    """Runtime mirror of `structure TickProcess` in `GLM.Boundary`."""

    def __init__(
        self,
        val_fn: Callable[[int], Fraction],
        bound_fn: Optional[Callable[[int], Fraction]],
        theorem_ref: str,
    ):
        self.val_fn = val_fn
        self.bound_fn = bound_fn
        self.theorem_ref = theorem_ref

    def step(self, t: int, target_eps: Optional[Fraction] = None) -> TickResult:
        if self.bound_fn is None:
            return TickResult(
                tick=t,
                val=self.val_fn(t),
                bound=None,
                status="REFUSED",
                refusal_reason="NO_CERTIFICATE",
                lean_theorem="GLM.Boundary.final_refusal_wall",
            )

        v = self.val_fn(t)
        b = self.bound_fn(t)
        assert isinstance(v, Fraction) and isinstance(b, Fraction), "Floats forbidden (D7)"
        assert b > 0, "Bound must remain strictly positive"

        if target_eps is not None and b >= target_eps:
            return TickResult(
                tick=t,
                val=v,
                bound=b,
                status="REFUSED",
                refusal_reason="UNDECIDED_WITHIN_BUDGET",
                lean_theorem=self.theorem_ref,
            )

        return TickResult(
            tick=t,
            val=v,
            bound=b,
            status="CERTIFIED",
            refusal_reason="",
            lean_theorem=self.theorem_ref,
        )


# 1. Catching Classical Impossibility #1: Doubling the cube (cbrt(2))
def bisection_cbrt2(t: int) -> Tuple[Fraction, Fraction]:
    lo, hi = Fraction(1, 1), Fraction(2, 1)
    for _ in range(t):
        mid = (lo + hi) / 2
        if mid * mid * mid <= 2:
            lo = mid
        else:
            hi = mid
    return lo, hi


cbrt2_process = TickProcess(
    val_fn=lambda t: (bisection_cbrt2(t)[0] + bisection_cbrt2(t)[1]) / 2,
    bound_fn=lambda t: (bisection_cbrt2(t)[1] - bisection_cbrt2(t)[0]) / 2,
    theorem_ref="GLM.Boundary.bisection_width",
)


# 2. Catching Classical Impossibility #2: Squaring the circle (pi via Machin)
def arctan_inv_series(inv_x: int, terms: int) -> Tuple[Fraction, Fraction]:
    """Exact alternating series enclosure for arctan(1 / inv_x)."""
    x_sq = Fraction(inv_x * inv_x, 1)
    term = Fraction(1, inv_x)
    total = Fraction(0, 1)
    for k in range(terms):
        denom = 2 * k + 1
        step_val = term / denom
        total = total + step_val if k % 2 == 0 else total - step_val
        term = term / x_sq
    rem_bound = term / (2 * terms + 1)
    return total, rem_bound


def machin_pi(t: int) -> Tuple[Fraction, Fraction]:
    terms = t + 1
    a1, b1 = arctan_inv_series(5, terms)
    a2, b2 = arctan_inv_series(239, terms)
    return 16 * a1 - 4 * a2, 16 * b1 + 4 * b2


pi_process = TickProcess(
    val_fn=lambda t: machin_pi(t)[0],
    bound_fn=lambda t: machin_pi(t)[1],
    theorem_ref="GLM.Boundary.enclosed_series_reachable",
)


# 3. The Single Remaining Wall: Uncomputable / Modulus-Free Stream (Chaitin Omega)
def omega_surrogate_lower_bound(t: int) -> Fraction:
    """Monotonic lower bound (halting prefix sum) with no computable error bound."""
    halting_ticks = {0, 2, 5, 11}
    return sum(
        (Fraction(1, 1 << (k + 1)) for k in range(t + 1) if k in halting_ticks),
        Fraction(0, 1),
    )


omega_process = TickProcess(
    val_fn=omega_surrogate_lower_bound,
    bound_fn=None,
    theorem_ref="GLM.Boundary.final_refusal_wall",
)


def check_cube_certificate(res: TickResult) -> bool:
    if res.status != "CERTIFIED" or res.val is None or res.bound is None:
        return False
    lo = res.val - res.bound
    hi = res.val + res.bound
    return (lo * lo * lo) < 2 < (hi * hi * hi)


def verify_all() -> bool:
    # Mark 1: cbrt(2) enclosure at tick 20
    r_cube = cbrt2_process.step(20)
    assert r_cube.status == "CERTIFIED"
    assert r_cube.bound == Fraction(1, 1 << 21)
    assert check_cube_certificate(r_cube)

    # Mark 2: Budget refusal when target precision exceeds current tick budget
    r_cube_budget = cbrt2_process.step(5, target_eps=Fraction(1, 1 << 20))
    assert r_cube_budget.status == "REFUSED"
    assert r_cube_budget.refusal_reason == "UNDECIDED_WITHIN_BUDGET"

    # Mark 3: pi Machin enclosure at tick 10
    r_pi = pi_process.step(10)
    assert r_pi.status == "CERTIFIED"
    assert r_pi.bound < Fraction(1, 10**14)

    # Mark 4: Omega refusal
    r_omega = omega_process.step(20)
    assert r_omega.status == "REFUSED"
    assert r_omega.refusal_reason == "NO_CERTIFICATE"

    # Mark 5: Mutation rejections (tampered bound on cbrt(2) must fail check)
    mutated_cube = TickResult(
        tick=20,
        val=r_cube.val,
        bound=Fraction(1, 1 << 60),  # Falsely shrunk bound
        status="CERTIFIED",
        refusal_reason="",
        lean_theorem="GLM.Boundary.bisection_width",
    )
    assert not check_cube_certificate(mutated_cube), "Mutated bound must be rejected"

    return True


if __name__ == "__main__":
    verified = verify_all()
    print(f"cbrt(2) @ t=20 : {cbrt2_process.step(20)}")
    print(f"pi      @ t=10 : {pi_process.step(10)}")
    print(f"Omega   @ t=20 : {omega_process.step(20)}")
    print(f"VERIFIED {verified}")
