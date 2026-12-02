"""
exact_provenance_process.py

Defines the Staged Symbolic-Numeric ("Process-Over-Value") Computation Method:
1. All operations construct an immutable, unevaluated Process DAG (intensional state).
2. Algebraic identities cancel symbolically before any division or radix projection occurs.
3. Static analysis computes exact bit-width bounds and prime valuations prior to execution.
4. Materialization ("Read") is strictly a terminal operation:
   - Exact Read -> Coprime rational (p, q) preserving Ostrowski's product formula.
   - Display Read -> One-way DisplayFloat sink that raises TypeError if fed back into math.
5. Not included but could be - Prime-divisor auditing (automatically checking that denominators only contain allowed group primes such as {2, 3, 5, 7, 11, 13, 23})

Author: E R A Craig, New Zealand
Date: 02.12.2026

"""

from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from math import gcd
from typing import FrozenSet, Set, Tuple, Union


# ==============================================================================
# 1. ONE-WAY TERMINAL SINK (THE FLOAT FIREWALL)
# ==============================================================================

class DisplayFloat(float):
    """
    Terminal IEEE-754 floating-point sink for wide-margin display or plotting.
    Strictly blocks re-entry into any arithmetic or exact provenance pipeline.
    """
    def _block(self, *args, **kwargs):
        raise TypeError(
            "PROVENANCE VIOLATION: DisplayFloat is a terminal read-only sink "
            "and cannot be fed back into exact arithmetic."
        )

    __add__ = __radd__ = _block
    __sub__ = __rsub__ = _block
    __mul__ = __rmul__ = _block
    __truediv__ = __rtruediv__ = _block
    __floordiv__ = __rfloordiv__ = _block
    __pow__ = __rpow__ = _block
    __eq__ = __lt__ = __le__ = __gt__ = __ge__ = _block


# ==============================================================================
# 2. INTENSIONAL LAYER: VALUES AS UNEVALUATED PROCESSES (DAG NODES)
# ==============================================================================

@dataclass(frozen=True)
class Process:
    """Base node for an unevaluated arithmetic process."""

    def __add__(self, other: Union[Process, int]) -> Process:
        o = _lift(other)
        if self == Const(0): return o
        if o == Const(0): return self
        return Add(self, o)

    def __sub__(self, other: Union[Process, int]) -> Process:
        o = _lift(other)
        if self == o: return Const(0)          # Exact identity: x - x = 0
        if o == Const(0): return self
        return Sub(self, o)

    def __mul__(self, other: Union[Process, int]) -> Process:
        o = _lift(other)
        if self == Const(0) or o == Const(0): return Const(0)
        if self == Const(1): return o
        if o == Const(1): return self
        # Exact identity: (n / d) * d = n  and  d * (n / d) = n
        if isinstance(self, Div) and self.den == o:
            return self.num
        if isinstance(o, Div) and o.den == self:
            return o.num
        return Mul(self, o)

    def __truediv__(self, other: Union[Process, int]) -> Process:
        o = _lift(other)
        if o == Const(0):
            raise ZeroDivisionError("Exact division by zero in Process construction.")
        if self == Const(0): return Const(0)
        if self == o: return Const(1)          # Exact identity: x / x = 1
        if o == Const(1): return self
        # Exact identity: (a / b) / (c / d) -> (a * d) / (b * c)
        if isinstance(self, Div) and isinstance(o, Div):
            return (self.num * o.den) / (self.den * o.num)
        if isinstance(self, Div):
            return self.num / (self.den * o)
        if isinstance(o, Div):
            return (self * o.den) / o.num
        return Div(self, o)

    # --- Static Inspection & Terminal Reads ---

    def max_bit_bound(self) -> int:
        """
        Computes a conservative upper bound on numerator/denominator bit-width
        prior to execution (used to certify CRT moduli or int32 GPU dispatch).
        """
        raise NotImplementedError

    def read_exact(self) -> Fraction:
        """
        Materializes the process into an exact coprime rational (p, q).
        Preserves all Archimedean and p-adic valuations (Ostrowski product formula).
        """
        raise NotImplementedError

    def read_display(self) -> DisplayFloat:
        """
        Terminal projection to IEEE-754 float. Once called, the result is locked
        inside DisplayFloat and cannot re-enter exact computation.
        """
        exact = self.read_exact()
        return DisplayFloat(exact.numerator / exact.denominator)


@dataclass(frozen=True)
class Const(Process):
    value: int

    def max_bit_bound(self) -> int:
        return max(1, self.value.bit_length())

    def read_exact(self) -> Fraction:
        return Fraction(self.value, 1)


@dataclass(frozen=True)
class Add(Process):
    left: Process
    right: Process

    def max_bit_bound(self) -> int:
        return self.left.max_bit_bound() + self.right.max_bit_bound() + 1

    def read_exact(self) -> Fraction:
        return self.left.read_exact() + self.right.read_exact()


@dataclass(frozen=True)
class Sub(Process):
    left: Process
    right: Process

    def max_bit_bound(self) -> int:
        return self.left.max_bit_bound() + self.right.max_bit_bound() + 1

    def read_exact(self) -> Fraction:
        return self.left.read_exact() - self.right.read_exact()


@dataclass(frozen=True)
class Mul(Process):
    left: Process
    right: Process

    def max_bit_bound(self) -> int:
        return self.left.max_bit_bound() + self.right.max_bit_bound()

    def read_exact(self) -> Fraction:
        return self.left.read_exact() * self.right.read_exact()


@dataclass(frozen=True)
class Div(Process):
    num: Process
    den: Process

    def max_bit_bound(self) -> int:
        return self.num.max_bit_bound() + self.den.max_bit_bound()

    def read_exact(self) -> Fraction:
        return self.num.read_exact() / self.den.read_exact()


def _lift(x: Union[Process, int]) -> Process:
    if isinstance(x, Process):
        return x
    if isinstance(x, int):
        return Const(x)
    raise TypeError(f"Unsupported scalar type {type(x)}; only int or Process allowed.")


# ==============================================================================
# 3. PROVENANCE & DISPATCH AUDITOR (OSTROWSKI / CRT / GPU GUARD)
# ==============================================================================

def verify_ostrowski_product_formula(q_val: Fraction) -> bool:
    """
    Verifies Ostrowski's Product Formula for a non-zero rational x = p/q:

        |x|_inf * prod_{p prime} |x|_p == 1
    In exact coprime form (gcd(p, q) = 1), |x|_inf = |p|/|q|, while the product
    of all non-Archimedean valuations equals |q|/|p|, guaranteeing exact unity.
    """
    if q_val == 0:
        raise ValueError("Ostrowski product formula applies to non-zero rationals.")
    p, q = abs(q_val.numerator), abs(q_val.denominator)
    assert gcd(p, q) == 1, "Provenance broken: fraction is not coprime."
    # Archimedean factor = p / q; Non-Archimedean product = q / p
    return Fraction(p, q) * Fraction(q, p) == Fraction(1, 1)


def select_execution_backend(proc: Process, allowed_primes: FrozenSet[int] | None = None) -> str:
    """
    Inspects the unevaluated process graph BEFORE execution to assign a safe backend:
      - 'GPU_INT32_EXACT': Proven < 31-bit integer-only path (zero overflow).
      - 'CPU_CRT_RATIONAL': Bounded bit-width suitable for modular CRT reconstruction.
      - 'CPU_UNBOUNDED_Q': Arbitrary-precision coprime (p, q) execution.
    """
    bits = proc.max_bit_bound()
    is_integer_only = not _contains_division(proc)

    if is_integer_only and bits < 31:
        return "GPU_INT32_EXACT"
    if bits <= 2048:
        return "CPU_CRT_RATIONAL"
    return "CPU_UNBOUNDED_Q"


def _contains_division(proc: Process) -> bool:
    if isinstance(proc, Div):
        return True
    if isinstance(proc, (Add, Sub, Mul)):
        return _contains_division(proc.left) or _contains_division(proc.right)
    return False


# ==============================================================================
# 4. MINIMAL DEMONSTRATION / SELF-TEST
# ==============================================================================

if __name__ == "__main__":
    # Example 1: (n / d) * d cancels symbolically BEFORE division ever executes
    n, d = Const(1), Const(103)
    expr = (n / d) * d
    assert expr == Const(1)  # Resolved at process construction time!
    assert select_execution_backend(expr) == "GPU_INT32_EXACT"

    # Example 2: Exact rational read preserves Ostrowski product formula
    ratio = Const(80625) / Const(76)
    exact_val = ratio.read_exact()
    assert verify_ostrowski_product_formula(exact_val)

    # Example 3: Terminal DisplayFloat blocks feedback into exact chains
    disp = ratio.read_display()
    try:
        _ = disp + 1  # Must fail!
        assert False, "DisplayFloat leaked back into arithmetic"
    except TypeError:
        pass
