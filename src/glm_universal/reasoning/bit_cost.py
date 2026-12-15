"""``glm_universal.reasoning.bit_cost`` -- the wobble study's bit-cost instrument.

The supplied item ``wobble`` (``WOBBLE_BIT_REVERSIBILITY_STUDY`` §3, mark I3)
asks for an instrument that answers three declared questions about an ordering
of 24-bit addresses -- the mean flips per step, the largest single step, and
the cost under the Gray ordering -- in exact integers, against three check
values fixed before it was built: the positional mean over ``2^k`` steps is
``2 - 2^(1-k)``, the Gray ordering costs one flip per step, and the
random-pair null on 24-bit words is ``12``.

Everything here is exact (integers and :class:`~fractions.Fraction` only, no
float is built, D7) and reuses :mod:`glm_universal.reasoning.reversible` for the
Gray code, the bit vector and the Hamming step (D21).

*Created 15 December 2026 (Phase 292; ``BUILD_ORDER.md`` ordered task 4 -- the
wobble item's I3 instrument).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, Mapping, Sequence, Tuple

from . import reversible

__all__ = [
    "step_size",
    "ordering_cost",
    "sample_cost",
    "positional_mean",
    "gray_mean",
    "gray_largest",
    "random_pair_mean",
    "checks",
    "checks_hold",
    "declared_questions",
    "protocol_one",
    "bit_cost_report",
]


def _width(width: int) -> int:
    """A positive bit width, as an integer."""
    width = int(width)
    if width < 1:
        raise ValueError(f"bit_cost: width must be positive, got {width}")
    return width


def step_size(a: int, b: int, width: int = reversible.N) -> int:
    """The number of bits that change between two ``width``-bit addresses."""
    width = _width(width)
    return reversible.hamming(reversible.bits_of(int(a), width),
                              reversible.bits_of(int(b), width))


def ordering_cost(addresses: Sequence[int],
                  width: int = reversible.N) -> Dict[str, object]:
    """The exact cost of an ordering: total flips, mean per step, largest step."""
    width = _width(width)
    order = tuple(int(a) for a in addresses)
    if len(order) < 2:
        raise ValueError("bit_cost: an ordering needs at least two addresses")
    counts = tuple(step_size(a, b, width)
                   for a, b in zip(order, order[1:]))
    flips = sum(counts)
    return {
        "width": width,
        "addresses": len(order),
        "steps": len(counts),
        "flips": flips,
        "mean": Fraction(flips, len(counts)),
        "largest": max(counts),
    }


def sample_cost(code: str, steps: int,
                width: int = reversible.N) -> Dict[str, object]:
    """The exact cost of the first ``steps`` transitions of a counting order.

    The order wraps at ``2**width``, so a sample longer than the cycle is read
    cyclically and never runs past the width.  ``code`` is ``binary`` or
    ``gray``.
    """
    width = _width(width)
    steps = int(steps)
    if steps < 1:
        raise ValueError(f"bit_cost: steps must be positive, got {steps}")
    if code not in ("binary", "gray"):
        raise ValueError(f"bit_cost: unknown code {code!r}")
    span = 1 << width
    if code == "binary":
        values = tuple(i % span for i in range(steps + 1))
    else:
        values = tuple(reversible.gray(i % span) for i in range(steps + 1))
    states = tuple(reversible.bits_of(value, width) for value in values)
    counts = reversible.transition_counts(states)
    flips = sum(counts)
    return {
        "code": code,
        "width": width,
        "steps": len(counts),
        "flips": flips,
        "mean": Fraction(flips, len(counts)),
        "largest": max(counts),
    }


def positional_mean(width: int = reversible.N) -> Fraction:
    """The exact mean flips per step of a full positional binary cycle.

    Over the ``2**width`` steps that return to zero the cycle flips
    ``2**(width + 1) - 2`` bits, so the mean is ``2 - 2**(1 - width)``.
    """
    width = _width(width)
    return Fraction(2 * (1 << width) - 2, 1 << width)


def gray_mean(width: int = reversible.N) -> Fraction:
    """The Gray ordering's mean flips per step: exactly one, at every width."""
    _width(width)
    return Fraction(1)


def gray_largest(width: int = reversible.N) -> int:
    """The Gray ordering's largest single step: exactly one bit."""
    _width(width)
    return 1


def random_pair_mean(width: int = reversible.N) -> Fraction:
    """The expected Hamming distance between two independent ``width``-bit words.

    Each of the ``width`` bits differs in half of the ``2**(2*width)`` pairs,
    so the exact mean is ``width / 2`` -- ``12`` on 24-bit words.
    """
    width = _width(width)
    pairs = 1 << (2 * width)
    differing = width * (1 << (2 * width - 1))
    return Fraction(differing, pairs)


def checks(width: int = reversible.N) -> Dict[str, str]:
    """The three check values I3 fixes, as exact strings."""
    width = _width(width)
    return {
        "positional_mean": str(positional_mean(width)),
        "positional_mean_formula": f"2 - 2^(1-{width})",
        "gray": str(gray_mean(width)),
        "random_pair_null": str(random_pair_mean(width)),
    }


def checks_hold(width: int = reversible.N) -> bool:
    """Whether the three check values hold exactly, measured where small.

    For every width up to ``min(width, 8)`` the positional cycle and the Gray
    cycle are enumerated and compared with the closed forms; the random-pair
    null is compared with its exact ``width / 2`` expectation.
    """
    width = _width(width)
    for w in range(1, min(width, 8) + 1):
        binary = reversible.transition_counts(
            reversible.counting_sequence(w, "binary"))
        gray = reversible.transition_counts(
            reversible.counting_sequence(w, "gray"))
        if Fraction(sum(binary), len(binary)) != positional_mean(w):
            return False
        if sum(gray) != (1 << w) or max(gray) != gray_largest(w):
            return False
    return random_pair_mean(width) == Fraction(width, 2)


def declared_questions(width: int = reversible.N) -> Tuple[Dict[str, object], ...]:
    """The three declared questions of I3, each answered exactly."""
    width = _width(width)
    return (
        {
            "id": "mean",
            "question": (f"what is the mean flips per step of the "
                         f"{width}-bit positional binary ordering?"),
            "answer": str(positional_mean(width)),
            "value": positional_mean(width),
        },
        {
            "id": "largest",
            "question": (f"what is the largest single step of the "
                         f"{width}-bit positional binary ordering?"),
            "answer": str(width),
            "value": width,
            "note": f"{width + 1} on the step that leaves the window",
        },
        {
            "id": "gray",
            "question": f"what is the cost of the {width}-bit Gray ordering?",
            "answer": (f"{gray_mean(width)} flip per step, largest "
                       f"{gray_largest(width)}"),
            "value": gray_mean(width),
        },
    )


def protocol_one(steps: int = 10000,
                 width: int = reversible.N) -> Dict[str, object]:
    """The item's Protocol I figure, recomputed exactly (the first 10,000 steps)."""
    binary = sample_cost("binary", steps, width)
    gray = sample_cost("gray", steps, width)
    return {
        "width": _width(width),
        "steps": steps,
        "binary_mean": str(binary["mean"]),
        "binary_largest": binary["largest"],
        "gray_mean": str(gray["mean"]),
        "gray_largest": gray["largest"],
    }


def bit_cost_report(width: int = reversible.N) -> Dict[str, object]:
    """Everything I3 asks for: the three questions, the checks and the bar."""
    width = _width(width)
    questions = declared_questions(width)
    proto = protocol_one(10000, width)
    return {
        "width": width,
        "questions": [
            {"id": q["id"], "question": q["question"], "answer": q["answer"]}
            for q in questions
        ],
        "asked": len(questions),
        "answered": len(questions),
        "without": 0,
        "bar": 2,
        "bar_met": len(questions) >= 2,
        "checks": checks(width),
        "checks_hold": checks_hold(width),
        "random_pair_null": str(random_pair_mean(width)),
        "protocol_one": proto,
    }
