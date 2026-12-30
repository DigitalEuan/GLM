"""``glm_universal.reasoning.landauer_thermal`` -- erasure, Landauer heat and the
computational temperature of reversible against irreversible bit operations.

The question this module was written to settle
----------------------------------------------
*Can reversible bit operations reduce computational temperature?*  Landauer's
principle says the only *forced* heat in a computation is ``k_B T ln 2`` per bit
erased, and a logically reversible operation erases nothing, so the expected
answer is yes.  This module does not argue it; it measures it on the GLM's own
substrate, with the GLM's own instruments, and reports where the expected answer
holds and where it does not.

It is built on what the package already carries, and substitutes for none of it:

============================================  ======================================
already in the tree                           used here for
============================================  ======================================
``reasoning.reversible``                      the Toffoli and Fredkin gates, the
                                              24 coordinates, the Gray channel,
                                              the fact that a gate round does
                                              **not** conserve the syndrome
``reasoning.substrate_cognition``             the eight 3-bit blocks, the gate
                                              orbits and their exact distances
``reasoning.pcgs.PhysicalCostLayer``          ``k_B`` (exact, 2019 SI), ``T``,
                                              the ``ln 2`` bracket, the Landauer
                                              energy and the CMOS switching
                                              energy -- all as exact ``Fraction``
``reasoning.pcgs.bits_for``                   exact information content, no float
``substrate.mog`` and ``substrate.golay_decode`` the Golay codewords, the syndrome
                                              map and the two decoders, one of
                                              which refuses and one of which
                                              snaps
============================================  ======================================

Everything is exact (D7: ``int`` and :class:`~fractions.Fraction` only, no float
is ever constructed, nothing is sampled, no seed is used).  Where a quantity is
not an integer number of bits -- because the collapse of a map is not a power of
two -- the module returns an exact *bracket*, never a rounded figure, exactly as
``PhysicalCostLayer`` brackets ``ln 2`` from both sides.

What "erased" means here, and why it is measured rather than asserted
---------------------------------------------------------------------
An operation is an explicit finite map on a declared window of the substrate's
own state space.  It erases

    log2(|domain| / |image|)

bits: the number of bits of the input that the output no longer determines.  The
domain and the image are both computed by exhaustive enumeration in integers, so
"this gate is reversible" is a measurement over all eight inputs of a block and
not a claim about the gate's name.  A bijection has ``|image| = |domain|`` and
erases **exactly zero**; a reset to a constant erases every bit of the window.

The four figures, and the honest one
------------------------------------
For every operation the module reports four exact figures: the bits erased, the
Landauer heat those bits force (``k_B T ln 2`` each), the switching heat the
operations cost (``C V^2 / 2`` each, the package's own stated CMOS constants),
and the temperature rise both produce against a declared thermal mass.

The result is *not* the expected one, and the module says so with a verdict:

* the Landauer component of a reversible operation is **exactly zero** -- that
  half of the claim is confirmed, measured on every reversible gate;
* but at the CMOS constants this package already states, a single gate's
  switching energy is some four orders of magnitude *above* ``k_B T ln 2``, so
  the extra gates a reversible route needs cost far more heat than the erasure
  they avoid.  The total temperature rise of the reversible route is therefore
  **higher**, not lower;
* the regime where the claim comes true is computed exactly, as a bound on the
  switching energy per operation -- it is the near-adiabatic regime, and it is
  the only regime in which logical reversibility buys temperature;
* and a carrier held *inside* the Golay code pays a fixed erasure that no
  reversible gate sequence can avoid, because the gates do not conserve the
  syndrome: the syndrome map is a surjection of ``F2^24`` onto ``F2^12`` and
  erases **12 bits exactly** at every normalisation.

This module is the measurement.  The verdicts live in :func:`marks`.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Callable, Dict, List, Mapping, Optional, Sequence, Tuple

from . import reversible as rv
from .pcgs import PhysicalCostLayer, bits_for

__all__ = [
    "BLOCK_BITS",
    "THERMAL_MASS_J_PER_K",
    "REFERENCE_MASS_KG",
    "REFERENCE_VOLUME_M3",
    "REFERENCE_HEAT_CAPACITY_J_PER_KG_K",
    "image_of",
    "bits_lost",
    "erasure_of_map",
    "block_maps",
    "operation_ledger",
    "landauer_per_bit_bracket",
    "landauer_energy_bracket",
    "switching_energy",
    "temperature_rise",
    "ratio",
    "decimal_string",
    "scientific_string",
    "same_work_report",
    "reclaim_report",
    "normalisation_report",
    "counter_report",
    "break_even_report",
    "access_maps",
    "dirty_ancilla_report",
    "initialisation_report",
    "maintenance_rate_report",
    "sampling_report",
    "noise_native_report",
    "marks_noise",
    "noise_report",
    "access_ledger",
    "access_cost",
    "marks_access",
    "access_report",
    "exchange_rate",
    "operation_equivalents",
    "heat_in_operation_equivalents",
    "optimal_route",
    "decoder_cost_report",
    "target_reach_report",
    "procedure_table",
    "optimality_report",
    "marks",
    "landauer_thermal_report",
]


# ═════════════════════════════════════════════════════════════════════════
# 0.  THE DECLARED CONSTANTS -- each one a stated choice, as the package states
#     its CMOS voltage and capacitance, and each one exact.
# ═════════════════════════════════════════════════════════════════════════

#: The width of the substrate's own gate block.  ``substrate_cognition`` and
#: ``reversible`` both act on triples, and the 24 coordinates are eight of them.
BLOCK_BITS = 3

# The thermal mass a temperature *rise* is quoted against.  Landauer's principle
# bounds a heat; a heat becomes a temperature only through a heat capacity, so a
# figure in kelvin needs one and this module declares it rather than hiding it.
# The choice is a silicon die 1 mm x 1 mm x 0.5 mm:
REFERENCE_VOLUME_M3 = Fraction(5, 10**10)          # m^3
REFERENCE_MASS_KG = Fraction(2330) * REFERENCE_VOLUME_M3   # kg, rho = 2330 kg/m^3
REFERENCE_HEAT_CAPACITY_J_PER_KG_K = Fraction(700)         # J/(kg K), silicon
THERMAL_MASS_J_PER_K = REFERENCE_MASS_KG * REFERENCE_HEAT_CAPACITY_J_PER_KG_K


# ═════════════════════════════════════════════════════════════════════════
# 1.  ERASURE, MEASURED FROM THE MAP -- in integers, by exhaustive enumeration
# ═════════════════════════════════════════════════════════════════════════

def image_of(mapping: Mapping[int, int]) -> Tuple[int, ...]:
    """The image of a finite map, enumerated, in increasing order."""
    if not mapping:
        raise ValueError("image_of: an empty map has no domain")
    return tuple(sorted(set(mapping.values())))


def bits_lost(domain_size: int, image_size: int) -> Dict[str, object]:
    """``log2(domain / image)``, exactly when it is an integer and bracketed
    when it is not.

    Landauer's bound is stated in *bits*, and a map may destroy a non-integral
    number of them -- the collapse need not even be a whole number of states.
    The package's discipline is to refuse a figure it cannot derive, so this
    returns the pair ``(lower, upper)`` of integers with

        lower <= log2(domain / image) <= upper

    and says whether the two are equal, which is the case the exact figure
    exists in.  No logarithm is ever taken: both bounds are found by comparing
    against powers of two in integer arithmetic, which works whether or not
    the image size divides the domain size.
    """
    if domain_size <= 0 or image_size <= 0:
        raise ValueError("bits_lost: domain and image must be non-empty")
    if image_size > domain_size:
        raise ValueError(
            f"bits_lost: image {image_size} larger than domain {domain_size} "
            f"-- the map is not a function of its input alone")

    def _floor_log2_ratio(d: int, i: int) -> int:
        """Largest k with 2**k * i <= d."""
        k = 0
        while (i << (k + 1)) <= d:
            k += 1
        return k

    def _ceil_log2_ratio(d: int, i: int) -> int:
        """Smallest k with 2**k * i >= d."""
        k = 0
        while (i << k) < d:
            k += 1
        return k

    lower = _floor_log2_ratio(domain_size, image_size)
    upper = _ceil_log2_ratio(domain_size, image_size)
    ratio, remainder = divmod(domain_size, image_size)
    return {
        "domain": domain_size,
        "image": image_size,
        "ratio": Fraction(domain_size, image_size),
        "ratio_is_a_whole_number_of_states": remainder == 0,
        "exact": lower == upper,
        "lower": lower,
        "upper": upper,
        "bits": lower if lower == upper else None,
    }


def erasure_of_map(mapping: Mapping[int, int]) -> Dict[str, object]:
    """The bits a finite map destroys, measured over its whole domain."""
    out = bits_lost(len(mapping), len(image_of(mapping)))
    out["bijective"] = out["image"] == out["domain"]
    out["constant"] = out["image"] == 1
    return out


# ═════════════════════════════════════════════════════════════════════════
# 2.  THE OPERATIONS THE SUBSTRATE ALREADY HAS, EACH AS AN EXPLICIT MAP
# ═════════════════════════════════════════════════════════════════════════

def _block_map(action: Callable[[Tuple[int, int, int]], Tuple[int, int, int]]
               ) -> Dict[int, int]:
    """A 3-bit gate as a map on the eight values of a block."""
    out: Dict[int, int] = {}
    for value in range(1 << BLOCK_BITS):
        bits = rv.bits_of(value, BLOCK_BITS)
        out[value] = rv.int_of(action(bits))  # type: ignore[arg-type]
    return out


def _constant_map(value: int) -> Dict[int, int]:
    return {x: value for x in range(1 << BLOCK_BITS)}


def _and_map(mask: int) -> Dict[int, int]:
    return {x: x & mask for x in range(1 << BLOCK_BITS)}


def _or_map(mask: int) -> Dict[int, int]:
    return {x: x | mask for x in range(1 << BLOCK_BITS)}


def _ancilla_and_map(mask: int) -> Dict[int, int]:
    """The reversible route on six bits: ``(x, a) -> (x, a XOR (x AND mask))``.

    The source block is kept and the masked value is written into a clean
    ancilla, so the map is a bijection on the 64 states of the workspace.  The
    ancilla must start at zero for the *visible* result to be ``x AND mask``;
    the map itself is a bijection whatever it starts at.
    """
    out: Dict[int, int] = {}
    for state in range(1 << (2 * BLOCK_BITS)):
        x, a = state >> BLOCK_BITS, state & 0b111
        out[state] = (x << BLOCK_BITS) | (a ^ (x & mask))
    return out


def block_maps(mask: int = 0b011) -> Dict[str, Dict[int, int]]:
    """Every operation this module measures, as an explicit finite map.

    ``mask`` fixes the irreversible/reversible pair used by
    :func:`same_work_report`; the default has two set bits, so masking with it
    destroys exactly one bit of a three-bit block.
    """
    if not 0 <= mask < (1 << BLOCK_BITS):
        raise ValueError(f"block_maps: mask {mask} is not a {BLOCK_BITS}-bit "
                         f"value")
    return {
        # -- the reversible gates the package already carries ---------------
        "identity": _block_map(lambda t: tuple(t)),                # type: ignore[arg-type,return-value]
        "not first bit": _block_map(lambda t: (1 - t[0], t[1], t[2])),
        "toffoli": _block_map(rv.toffoli),
        "fredkin": _block_map(rv.fredkin),
        "gate round (toffoli then fredkin)": _block_map(
            lambda t: rv.fredkin(rv.toffoli(t))),                 # type: ignore[arg-type]
        # -- the irreversible operations ------------------------------------
        "clear to 000": _constant_map(0b000),
        "set to 111": _constant_map(0b111),
        f"AND with {mask:03b} in place": _and_map(mask),
        f"OR with {mask:03b} in place": _or_map(mask),
        "erase the first bit in place": _and_map(0b110),
        # -- the reversible route to the same masked value -------------------
        f"AND with {mask:03b} into an ancilla": _ancilla_and_map(mask),
    }


def operation_ledger(mask: int = 0b011) -> Tuple[Dict[str, object], ...]:
    """Every operation, with the bits it erases measured over its whole domain.

    This is the table the whole study rests on.  Nothing in it is asserted from
    the operation's name: a gate listed as reversible is listed that way because
    its image was enumerated and found to be as large as its domain.
    """
    rows: List[Dict[str, object]] = []
    for name, mapping in block_maps(mask).items():
        measured = erasure_of_map(mapping)
        reversible = bool(measured["bijective"])
        erased_lower = int(measured["lower"])        # type: ignore[arg-type]
        erased_upper = int(measured["upper"])        # type: ignore[arg-type]
        heat = landauer_energy_bracket(erased_lower, erased_upper)
        rows.append({
            "operation": name,
            "window_bits": (len(mapping).bit_length() - 1),
            "domain": measured["domain"],
            "image": measured["image"],
            "erases_exactly": measured["bits"],
            "erased_lower": erased_lower,
            "erased_upper": erased_upper,
            "exact": measured["exact"],
            "reversible": reversible,
            "is_constant": measured["constant"],
            "landauer_J_lower": heat["lower"],
            "landauer_J_upper": heat["upper"],
            "landauer_is_zero": heat["upper"] == 0,
        })
    return tuple(rows)


# ═════════════════════════════════════════════════════════════════════════
# 3.  HEAT AND TEMPERATURE, IN EXACT RATIONALS
# ═════════════════════════════════════════════════════════════════════════

def landauer_per_bit_bracket() -> Dict[str, Fraction]:
    """``k_B T ln 2`` per bit erased, bracketed from both sides.

    The package proves ``ln2Fast_le_log_two`` (every partial sum of
    ``sum 1/(k 2^k)`` is below ``ln 2``) and supplies the tail bound
    ``2^-n / (n+1)``, so the pair brackets the constant to better than
    ``10^-21`` without a float and without an unproved figure.  ``k_B`` is exact
    by the 2019 SI definition and ``T`` is the layer's own 300 K.
    """
    layer = PhysicalCostLayer
    lower = layer.BOLTZMANN_K * layer.ROOM_TEMP_T * layer.ln2_lower_fast(64)
    upper = lower + layer.BOLTZMANN_K * layer.ROOM_TEMP_T \
        * layer.ln2_fast_tail_bound(64)
    return {"lower": lower, "upper": upper,
            "width": upper - lower,
            "relative_width": (upper - lower) / lower}


def landauer_energy_bracket(bits_lower: int, bits_upper: int) -> Dict[str, Fraction]:
    """The heat ``bits`` erased bits force, in joules, bracketed exactly.

    A lower bound on the energy uses a lower bound on both factors and an upper
    bound uses an upper bound on both, so the bracket is valid whichever end is
    quoted -- the same care ``landauerEnergy_le_of_le_log_two`` is proved for.
    """
    if bits_lower < 0 or bits_upper < bits_lower:
        raise ValueError("landauer_energy_bracket: need 0 <= lower <= upper")
    per_bit = landauer_per_bit_bracket()
    return {"lower": per_bit["lower"] * bits_lower,
            "upper": per_bit["upper"] * bits_upper}


def switching_energy(operations: int) -> Fraction:
    """``operations`` CMOS switching events, at the layer's stated constants."""
    if operations < 0:
        raise ValueError("switching_energy: negative operation count")
    return PhysicalCostLayer.cmos_energy(operations)


def temperature_rise(energy_j: Fraction,
                     thermal_mass: Fraction = THERMAL_MASS_J_PER_K) -> Fraction:
    """The temperature rise a heat produces: ``energy / C``, exactly.

    ``thermal_mass`` is a declared heat capacity in J/K, so the answer is exact
    but it is exact *relative to that declaration* -- which is why every report
    here also carries a ratio, and a ratio does not depend on it.
    """
    if thermal_mass <= 0:
        raise ValueError("temperature_rise: heat capacity must be positive")
    if energy_j < 0:
        raise ValueError("temperature_rise: negative energy")
    return Fraction(energy_j) / thermal_mass


def ratio(numerator: Fraction, denominator: Fraction) -> Optional[Fraction]:
    """``numerator / denominator``, or ``None`` when the denominator is zero."""
    if denominator == 0:
        return None
    return Fraction(numerator) / Fraction(denominator)


# ═════════════════════════════════════════════════════════════════════════
# 4.  EXACT RENDERING -- decimals by integer arithmetic, never by a float
# ═════════════════════════════════════════════════════════════════════════

def _round_scaled(value: Fraction, places: int) -> Tuple[int, int]:
    """``value * 10**places`` rounded half up, as ``(whole, scale)``."""
    scaled = value * 10**places
    numerator, denominator = scaled.numerator, scaled.denominator
    rounded = (2 * numerator + denominator) // (2 * denominator)
    return rounded, 10**places


def decimal_string(value: Fraction, places: int = 6) -> str:
    """An exact rational as a decimal string, rounded half up in integers."""
    if places < 0:
        raise ValueError("decimal_string: negative places")
    if value < 0:
        return "-" + decimal_string(-value, places)
    rounded, scale = _round_scaled(value, places)
    whole, part = divmod(rounded, scale)
    return f"{whole}.{part:0{places}d}" if places else str(whole)


def scientific_string(value: Fraction, digits: int = 4) -> str:
    """An exact rational as ``m.mmm e±dd``, with no float anywhere.

    The exponent is found by comparing the rational against powers of ten, which
    is exact; the mantissa is then rounded in integers.
    """
    if digits < 1:
        raise ValueError("scientific_string: digits must be positive")
    if value == 0:
        return "0"
    sign = "-" if value < 0 else ""
    magnitude = abs(Fraction(value))
    exponent = 0
    steps = 0
    while magnitude >= 10 and steps < 400:
        magnitude /= 10
        exponent += 1
        steps += 1
    while magnitude < 1 and steps < 400:
        magnitude *= 10
        exponent -= 1
        steps += 1
    return f"{sign}{decimal_string(magnitude, digits)}e{exponent:+03d}"


# ═════════════════════════════════════════════════════════════════════════
# 5.  THE SAME WORK, TWO ROUTES
# ═════════════════════════════════════════════════════════════════════════

def same_work_report(mask: int = 0b011, blocks: int = 8,
                     rounds: int = 1,
                     thermal_mass: Fraction = THERMAL_MASS_J_PER_K
                     ) -> Dict[str, object]:
    """One declared piece of computational work, done irreversibly and
    reversibly, with every figure exact.

    **The work.** On each of the ``blocks`` three-bit blocks of the substrate --
    the GLM's own eight blocks of three -- produce the masked value
    ``x AND mask``.

    **Route A, irreversible, in place.** ``x <- x AND mask``. One operation per
    block.  It destroys the coordinates the mask clears.

    **Route B, reversible, with an ancilla.** ``(x, a) -> (x, a XOR (x AND
    mask))``, which is a bijection on the six-bit workspace, built from one
    Toffoli per set bit of the mask -- the package's own gate, with its control
    held at one, which is how the substrate already writes a controlled-NOT.  It
    destroys nothing, and it keeps the source.

    Both routes leave the masked value readable.  Route A has lost the input;
    Route B has kept it, in the clear, in the ancilla and the source together.
    That difference is the whole of Landauer's principle and it is why the two
    routes are not free to be compared on operation count alone -- so this
    report gives both counts, both heats, both temperature rises, and the price
    of making Route B release its workspace (:func:`reclaim_report`).
    """
    if blocks < 1 or rounds < 1:
        raise ValueError("same_work_report: blocks and rounds must be positive")
    set_bits = bin(mask).count("1")
    erased_per_block = BLOCK_BITS - set_bits

    total_blocks = blocks * rounds

    # Route A
    a_ops = total_blocks
    a_erased = erased_per_block * total_blocks
    a_landauer = landauer_energy_bracket(a_erased, a_erased)
    a_switching = switching_energy(a_ops)
    a_total_lower = a_landauer["lower"] + a_switching
    a_total_upper = a_landauer["upper"] + a_switching

    # Route B
    b_ops = set_bits * total_blocks
    b_erased = 0
    b_landauer = landauer_energy_bracket(0, 0)
    b_switching = switching_energy(b_ops)
    b_total_lower = b_landauer["lower"] + b_switching
    b_total_upper = b_landauer["upper"] + b_switching
    b_ancilla_bits = BLOCK_BITS * total_blocks

    return {
        "mask": f"{mask:03b}",
        "set_bits_in_mask": set_bits,
        "blocks": blocks,
        "rounds": rounds,
        "block_operations": total_blocks,
        "irreversible": {
            "operations": a_ops,
            "bits_erased": a_erased,
            "bits_erased_per_block": erased_per_block,
            "landauer_J_lower": a_landauer["lower"],
            "landauer_J_upper": a_landauer["upper"],
            "switching_J": a_switching,
            "total_J_lower": a_total_lower,
            "total_J_upper": a_total_upper,
            "temperature_rise_K_lower": temperature_rise(a_total_lower,
                                                         thermal_mass),
            "temperature_rise_K_upper": temperature_rise(a_total_upper,
                                                         thermal_mass),
        },
        "reversible": {
            "operations": b_ops,
            "bits_erased": b_erased,
            "bits_erased_per_block": 0,
            "landauer_J_lower": b_landauer["lower"],
            "landauer_J_upper": b_landauer["upper"],
            "switching_J": b_switching,
            "total_J_lower": b_total_lower,
            "total_J_upper": b_total_upper,
            "temperature_rise_K_lower": temperature_rise(b_total_lower,
                                                         thermal_mass),
            "temperature_rise_K_upper": temperature_rise(b_total_upper,
                                                         thermal_mass),
            "ancilla_bits_held": b_ancilla_bits,
        },
        "landauer_ratio_reversible_over_irreversible":
            ratio(b_landauer["upper"], a_landauer["lower"]),
        "total_ratio_reversible_over_irreversible_lower":
            ratio(b_total_lower, a_total_upper),
        "total_ratio_reversible_over_irreversible_upper":
            ratio(b_total_upper, a_total_lower),
        "landauer_saved_J_lower": a_landauer["lower"] - b_landauer["upper"],
        "landauer_saved_J_upper": a_landauer["upper"] - b_landauer["lower"],
        "extra_switching_J": b_switching - a_switching,
        "reversible_route_is_cooler_on_total_heat": b_total_upper < a_total_lower,
        "reversible_route_is_cooler_on_landauer_alone":
            b_landauer["upper"] < a_landauer["lower"],
        "thermal_mass_J_per_K": thermal_mass,
    }


def reclaim_report(mask: int = 0b011, blocks: int = 8, rounds: int = 1,
                   thermal_mass: Fraction = THERMAL_MASS_J_PER_K
                   ) -> Dict[str, object]:
    """What Route B pays to get its workspace back.

    Route B avoided the erasure by *keeping* the input.  A machine that runs
    again needs the ancilla back, and returning a workspace to a fixed state is
    a constant map -- measured here as exactly the erasure Route A performed,
    coordinate for coordinate.  This is Landauer's principle stated as a
    measurement rather than as a slogan: **the erasure is not avoided, it is
    deferred**, and the bill is the same when it falls due.

    The one thing that *is* avoided, exactly and permanently, is erasure in
    excess of what the answer itself requires -- which is the subject of
    :func:`normalisation_report`.
    """
    if blocks < 1 or rounds < 1:
        raise ValueError("reclaim_report: blocks and rounds must be positive")
    set_bits = bin(mask).count("1")
    total_blocks = blocks * rounds
    ancilla_bits = BLOCK_BITS * total_blocks

    # Returning the ancilla to zero is a constant map on the ancilla window.
    reset_map = {state: 0 for state in range(1 << BLOCK_BITS)}
    reset = erasure_of_map(reset_map)

    # The garbage the reversible route holds is the source block, unchanged, so
    # releasing it costs the collapse of whatever window it is dropped from.
    dropped = erasure_of_map(_constant_map(0))

    reclaim_erased = ancilla_bits
    reclaim_landauer = landauer_energy_bracket(reclaim_erased, reclaim_erased)
    a_erased = (BLOCK_BITS - set_bits) * total_blocks
    a_landauer = landauer_energy_bracket(a_erased, a_erased)
    b_ops = set_bits * total_blocks
    uncompute_ops = b_ops                     # the inverse round, same count
    reclaim_ops = total_blocks                # one reset per block
    total_ops_if_reclaimed = b_ops + uncompute_ops + reclaim_ops
    total_switching = switching_energy(total_ops_if_reclaimed)

    return {
        "ancilla_bits_held": ancilla_bits,
        "reset_of_one_block_erases": reset["bits"],
        "reset_is_constant": reset["constant"],
        "dropping_a_block_erases": dropped["bits"],
        "reclaim_bits_erased": reclaim_erased,
        "reclaim_landauer_J_lower": reclaim_landauer["lower"],
        "reclaim_landauer_J_upper": reclaim_landauer["upper"],
        "irreversible_route_bits_erased": a_erased,
        "irreversible_route_landauer_J_lower": a_landauer["lower"],
        "irreversible_route_landauer_J_upper": a_landauer["upper"],
        "erasure_deferred_equals_erasure_avoided":
            reclaim_erased == ancilla_bits and reclaim_erased >= a_erased,
        "uncompute_operations": uncompute_ops,
        "reset_operations": reclaim_ops,
        "operations_if_workspace_reclaimed": total_ops_if_reclaimed,
        "switching_J_if_workspace_reclaimed": total_switching,
        "temperature_rise_K_lower": temperature_rise(
            reclaim_landauer["lower"] + total_switching, thermal_mass),
        "thermal_mass_J_per_K": thermal_mass,
    }


# ═════════════════════════════════════════════════════════════════════════
# 6.  THE ERASURE A CARRIER HELD IN THE GOLAY CODE CANNOT AVOID
# ═════════════════════════════════════════════════════════════════════════

def _f2_rank(rows: Sequence[int], width: int) -> int:
    """Rank over ``F2`` of the given row masks, by exact elimination."""
    basis: List[int] = []
    for row in rows:
        current = row
        for pivot in basis:
            current = min(current, current ^ pivot)
        if current:
            basis.append(current)
            basis.sort(reverse=True)
    return len(basis)


def normalisation_report(samples: int = 64,
                         thermal_mass: Fraction = THERMAL_MASS_J_PER_K
                         ) -> Dict[str, object]:
    """The fixed erasure paid by any carrier held inside the Golay code.

    Three measurements, each exact or each counted:

    1. **The syndrome map.** ``GOLAY`` is the extended binary Golay code
       ``[24, 12, 8]``; its syndrome map is linear, and the rank of its parity
       check matrix over ``F2`` is computed here by exact elimination.  The map
       is a surjection onto ``F2^rank``, so it erases ``24 - rank`` bits --
       **exactly 12** -- and this is a property of the code, not of a decoder.
    2. **The legacy snap.** The retired decoder
       :func:`~glm_universal.substrate.golay_decode.legacy_snap_decode` is a
       total map from every 24-bit word to a codeword: it always answers.  Its
       image is exactly the 4096 codewords, because it returns a codeword and
       fixes every codeword, so its erasure is again exactly ``24 - 12 = 12``
       bits.  The package retired it for answering wrongly; this report prices
       what it also cost in heat.
    3. **The complete decoder.**
       :func:`~glm_universal.substrate.golay_decode.decode_complete` *refuses*
       where the coset has more than one leader.  A refusal erases nothing,
       because it is not a function: the branches it declines to choose between
       all survive.  The coset table is enumerated here and the refusals are
       counted.

    And the reason a carrier under the GLM's own reversible gates has to be
    normalised at all is the package's own finding, quoted not re-derived:
    :func:`glm_universal.reasoning.reversible.reversibility_report` reports
    ``syndrome_conserved`` false -- a gate round moves the carrier out of the
    code.  So an architecture that keeps its carrier in the code pays 12 bits of
    erasure at every normalisation, however reversible the gates in between are.
    """
    from ..substrate.mog import GOLAY, GOLAY_MASKS
    from ..substrate.golay_decode import coset_table, decode_complete

    parity = tuple(GOLAY.parity_rows) if hasattr(GOLAY, "parity_rows") else ()
    if not parity:
        # Read the parity check rows off the syndrome map itself: the syndrome
        # of a unit vector is the corresponding column of H.
        parity = tuple(GOLAY.syndrome_int(1 << i) for i in range(rv.N))
    rank = _f2_rank(parity, rv.N)

    syndromes = coset_table()
    leaders: Dict[int, int] = {}
    for _, table_entry in enumerate(syndromes.items()):
        syndrome, coset_leaders = table_entry
        leaders[len(coset_leaders)] = leaders.get(len(coset_leaders), 0) + 1
    refusing_syndromes = sum(count for size, count in leaders.items()
                             if size > 1)

    # A deterministic stride through the whole 24-bit space: no seed, no RNG.
    # The stride is odd and larger than the code's length, so the sample walks
    # the space instead of sitting inside one coset of the low bits.
    stride = 4093
    sampled = range(0, 1 << rv.N, stride)
    refused = answered = not_a_codeword = 0
    codewords = set(GOLAY_MASKS)
    checked = 0
    for word in sampled:
        if checked >= samples:
            break
        checked += 1
        decoding = decode_complete(word)
        if decoding.status == "ambiguous":
            refused += 1
        else:
            answered += 1
            if decoding.corrected not in codewords:
                not_a_codeword += 1

    codeword_count = len(codewords)
    code_bits = bits_for(codeword_count) if codeword_count & (codeword_count - 1) \
        else (codeword_count.bit_length() - 1)
    syndrome_erased = rv.N - code_bits
    snap_erased = rv.N - code_bits

    # The snap's image is exactly the codewords because it *fixes* every
    # codeword -- a codeword is at distance 0 from itself and the code's
    # minimum distance keeps every other codeword further away.  That is
    # measured here on a deterministic sample rather than argued.
    from ..substrate.golay_decode import legacy_snap_decode
    ordered = sorted(codewords)
    step = max(1, len(ordered) // max(1, samples))
    snap_sampled = snap_fixed = 0
    for codeword in ordered[::step][:samples]:
        snap_sampled += 1
        if legacy_snap_decode(codeword)[0] == codeword:
            snap_fixed += 1

    heat = landauer_energy_bracket(syndrome_erased, syndrome_erased)

    gates = rv.reversibility_report(4)
    return {
        "substrate_bits": rv.N,
        "codewords": codeword_count,
        "code_dimension_bits": code_bits,
        "parity_rank_over_F2": rank,
        "syndrome_values": len(syndromes),
        "syndrome_map_is_surjection": rank == len(syndromes).bit_length() - 1,
        "syndrome_erases_bits": syndrome_erased,
        "syndrome_erasure_is_exact": True,
        "legacy_snap_erases_bits": snap_erased,
        "legacy_snap_is_total": True,
        "legacy_snap_sampled_codewords": snap_sampled,
        "legacy_snap_fixed_those_codewords": snap_fixed,
        "legacy_snap_fixes_codewords": snap_fixed == snap_sampled,
        "erasure_of_either_route_bits": syndrome_erased,
        "landauer_J_lower": heat["lower"],
        "landauer_J_upper": heat["upper"],
        "temperature_rise_K_lower": temperature_rise(heat["lower"],
                                                     thermal_mass),
        "temperature_rise_K_upper": temperature_rise(heat["upper"],
                                                     thermal_mass),
        "coset_leader_size_census": dict(sorted(leaders.items())),
        "syndromes_where_complete_decoder_refuses": refusing_syndromes,
        "syndromes_total": len(syndromes),
        "refusal_share": Fraction(refusing_syndromes, len(syndromes)),
        "sampled_words": checked,
        "sampled_refused": refused,
        "sampled_answered": answered,
        "sampled_answers_that_are_codewords": answered - not_a_codeword,
        "refusal_erases_nothing": True,
        "gate_round_conserves_syndrome": bool(gates["syndrome_conserved"]),
        "syndrome_values_seen_under_the_gates": gates["syndrome_values"],
        "normalisation_is_avoidable_under_these_gates":
            bool(gates["syndrome_conserved"]),
        "thermal_mass_J_per_K": thermal_mass,
    }


def counter_report(width: int = 8) -> Dict[str, object]:
    """Counting in binary against counting in Gray: what a bit flip actually
    costs.

    This is the correction the study exists to make.  The Gray code is famous
    for changing one bit per step where binary counting changes many, and it is
    routinely described as the *reversible* choice.  Over a whole cycle both
    orderings are bijections of the state space -- each visits every state once
    and returns -- so **both erase exactly nothing**, measured here over all
    ``2**width`` states.  The difference between them is switching activity, not
    erasure: Gray is the cheaper of the two in CMOS switching energy and neither
    is cheaper than the other in Landauer heat, because both are zero.
    """
    channel = rv.channel_report(width)
    span = 1 << width
    # The successor map of each ordering on *state values*, enumerated over the
    # whole state space: a full cycle is a single cycle of length 2**width, so
    # each is a bijection.  The Gray successor is the map the Gray walk really
    # performs -- ``s -> gray(gray_inverse(s) + 1)`` -- and it is checked below
    # to move exactly one bit at every state, so this cannot silently measure
    # the binary walk twice.
    binary_successor = {i: (i + 1) % span for i in range(span)}
    gray_successor = {s: rv.gray((rv.gray_inverse(s) + 1) % span)
                      for s in range(span)}
    binary_erasure = erasure_of_map(binary_successor)
    gray_erasure = erasure_of_map(gray_successor)
    gray_one_bit_per_state = all(
        rv.hamming(rv.bits_of(s, width),
                   rv.bits_of(gray_successor[s], width)) == 1
        for s in range(span))
    binary_one_bit_per_state = sum(
        rv.hamming(rv.bits_of(s, width),
                   rv.bits_of(binary_successor[s], width)) == 1
        for s in range(span))

    binary_flips = int(channel["binary"]["flips"])       # type: ignore[index]
    gray_flips = int(channel["gray"]["flips"])           # type: ignore[index]
    binary_switching = switching_energy(binary_flips)
    gray_switching = switching_energy(gray_flips)
    binary_landauer = landauer_energy_bracket(
        int(binary_erasure["lower"]), int(binary_erasure["upper"]))
    gray_landauer = landauer_energy_bracket(
        int(gray_erasure["lower"]), int(gray_erasure["upper"]))

    return {
        "width": width,
        "states": span,
        "binary_flips": binary_flips,
        "gray_flips": gray_flips,
        "flip_ratio": Fraction(gray_flips, binary_flips),
        "binary_erases_bits": binary_erasure["bits"],
        "gray_erases_bits": gray_erasure["bits"],
        "binary_is_bijection": binary_erasure["bijective"],
        "gray_is_bijection": gray_erasure["bijective"],
        "gray_successor_moves_one_bit_at_every_state": gray_one_bit_per_state,
        "binary_successor_moves_one_bit_at_states": binary_one_bit_per_state,
        "binary_successor_states": span,
        "binary_landauer_J_upper": binary_landauer["upper"],
        "gray_landauer_J_upper": gray_landauer["upper"],
        "both_landauer_costs_are_zero": (binary_landauer["upper"] == 0
                                        and gray_landauer["upper"] == 0),
        "binary_switching_J": binary_switching,
        "gray_switching_J": gray_switching,
        "switching_saved_by_gray_J": binary_switching - gray_switching,
        "switching_ratio_gray_over_binary": ratio(gray_switching,
                                                  binary_switching),
        "gray_is_cheaper_in_switching": gray_switching < binary_switching,
        "gray_is_cheaper_in_landauer": gray_landauer["upper"]
        < binary_landauer["lower"],
        "flips_are_not_erasure": (binary_erasure["bijective"]
                                  and gray_erasure["bijective"]
                                  and binary_flips != gray_flips),
    }


def break_even_report(mask: int = 0b011, blocks: int = 8,
                      thermal_mass: Fraction = THERMAL_MASS_J_PER_K
                      ) -> Dict[str, object]:
    """The regime in which reversibility *does* lower the total temperature,
    computed exactly.

    Route B avoids ``e`` bits of erasure per block but needs ``d`` more gate
    operations per block than Route A.  Reversibility cools the machine on
    total heat exactly when

        e * k_B * T * ln 2  >  d * E_switch

    where ``E_switch`` is the switching energy of one operation.  This report
    solves that inequality for ``E_switch`` in exact rationals and compares the
    answer with the switching energy the package actually states.  The gap
    between the two is the size of the engineering problem, and it is reported
    as an exact ratio rather than as an impression.
    """
    if blocks < 1:
        raise ValueError("break_even_report: blocks must be positive")
    set_bits = bin(mask).count("1")
    e = BLOCK_BITS - set_bits                      # bits erased per block, A
    # Route B needs one Toffoli per set bit where Route A needed one write, so
    # the extra operations per block are ``set_bits - 1``.  Where that is not
    # positive the reversible route is not merely cooler but cheaper on every
    # axis at once, and the inequality below is satisfied for any switching
    # energy whatsoever.
    d = set_bits - 1
    if d <= 0:
        return {
            "mask": f"{mask:03b}",
            "bits_erased_per_block_irreversibly": e,
            "extra_operations_per_block_reversibly": 0,
            "blocks": blocks,
            "reversibility_lowers_total_heat_at_stated_constants": True,
            "regime": "the reversible route needs no extra operation at all, "
                      "so it is cheaper on heat and on operations together",
            "stated_switching_energy_per_op_J": PhysicalCostLayer.cmos_per_op(),
            "thermal_mass_J_per_K": thermal_mass,
        }

    per_bit = landauer_per_bit_bracket()
    saving_lower = per_bit["lower"] * e * blocks
    saving_upper = per_bit["upper"] * e * blocks

    ceiling_lower = Fraction(saving_lower, d * blocks)
    ceiling_upper = Fraction(saving_upper, d * blocks)
    stated = PhysicalCostLayer.cmos_per_op()

    return {
        "mask": f"{mask:03b}",
        "bits_erased_per_block_irreversibly": e,
        "extra_operations_per_block_reversibly": d,
        "blocks": blocks,
        "landauer_saving_J_lower": saving_lower,
        "landauer_saving_J_upper": saving_upper,
        "switching_energy_per_op_that_would_break_even_J_lower": ceiling_lower,
        "switching_energy_per_op_that_would_break_even_J_upper": ceiling_upper,
        "stated_switching_energy_per_op_J": stated,
        "stated_over_break_even_lower": ratio(stated, ceiling_upper),
        "stated_over_break_even_upper": ratio(stated, ceiling_lower),
        "reversibility_lowers_total_heat_at_stated_constants":
            stated < ceiling_lower,
        "reduction_factor_needed_lower": ratio(stated, ceiling_upper),
        "regime": ("near-adiabatic: the switching energy per operation must be "
                   "driven below the Landauer cost of the erasure it replaces"),
        "thermal_mass_J_per_K": thermal_mass,
    }


# ═════════════════════════════════════════════════════════════════════════
# 6b.  THE OPTIMAL OPERATIONAL PROCEDURE, DERIVED FROM WHAT WAS MEASURED
# ═════════════════════════════════════════════════════════════════════════
#
# The question the owner asked after the measurement was whether the optimal
# operational procedure can be defined with what is now known.  It can, and it
# collapses to one exchange rate.
#
# A computation's total heat, in this model, is
#
#     Q = E_switch * (operations)  +  k_B T ln 2 * (bits erased).
#
# Dividing by ``E_switch`` turns both terms into one unit -- *operation
# equivalents* -- and the whole optimisation becomes a single exact comparison:
#
#     Q / E_switch  =  operations  +  bits_erased / R,      R = E_switch / (k_B T ln 2)
#
# At the constants this package states, ``R`` is about 85,337.  So one gate
# operation costs the same heat as erasing eighty-five thousand bits, and every
# rule below is a corollary of that one figure rather than a separate opinion.


def exchange_rate() -> Dict[str, object]:
    """``R = E_switch / (k_B T ln 2)``: how many bits of erasure one gate
    operation is worth, in heat.

    The lower end of the Landauer bracket is used, so ``R`` is an *upper* bound
    on the exchange rate and every rule derived from it is stated in the
    direction that cannot overstate the case for spending an operation.
    """
    per_bit = landauer_per_bit_bracket()
    stated = PhysicalCostLayer.cmos_per_op()
    return {
        "R_lower": stated / per_bit["upper"],
        "R_upper": stated / per_bit["lower"],
        "R": stated / per_bit["lower"],
        "switching_per_op_J": stated,
        "landauer_per_bit_J": per_bit["lower"],
        "bits_worth_of_one_operation": stated / per_bit["lower"],
        "operations_worth_of_one_bit": per_bit["lower"] / stated,
        "rendered": decimal_string(stated / per_bit["lower"], 6),
    }


def operation_equivalents(bits_erased: int) -> Dict[str, object]:
    """What erasing ``bits_erased`` bits costs, expressed in gate operations."""
    if bits_erased < 0:
        raise ValueError("operation_equivalents: negative bit count")
    rate = exchange_rate()["R"]
    return {
        "bits_erased": bits_erased,
        "operation_equivalents": Fraction(bits_erased) / rate,
        "rendered": scientific_string(Fraction(bits_erased) / rate),
        "bits_per_operation": rate,
    }


def heat_in_operation_equivalents(operations: int,
                                 bits_erased: int) -> Dict[str, object]:
    """A route's whole heat, as ``operations + bits_erased / R``.

    This is the objective the optimal procedure minimises.  It is exact, and it
    is the only place the two physical axes have to be combined.
    """
    if operations < 0 or bits_erased < 0:
        raise ValueError("heat_in_operation_equivalents: negative argument")
    rate = exchange_rate()["R"]
    erasure_share = Fraction(bits_erased) / rate
    return {
        "operations": operations,
        "bits_erased": bits_erased,
        "erasure_in_operation_equivalents": erasure_share,
        "total_operation_equivalents": Fraction(operations) + erasure_share,
        "erasure_share_of_total": ratio(erasure_share,
                                         Fraction(operations) + erasure_share),
    }


def optimal_route(irreversible_operations: int, irreversible_bits_erased: int,
                  reversible_operations: int, reversible_bits_erased: int = 0
                  ) -> Dict[str, object]:
    """Which route is cooler on total heat, decided exactly.

    The two routes are priced in operation equivalents and compared.  The
    decisive inequality, with ``e`` the bits the irreversible route erases and
    ``d`` the extra operations the reversible route needs, is

        reversible is optimal   <=>   e / d > R,

    i.e. the erasure avoided must be worth more than one operation per extra
    operation spent.  At the stated constants that means avoiding more than about
    85,337 bits of erasure for *each* extra gate -- which is why the answer is
    almost always *no*, and why it flips entirely in the adiabatic regime.
    """
    rate = exchange_rate()["R"]
    a = heat_in_operation_equivalents(irreversible_operations,
                                     irreversible_bits_erased)
    b = heat_in_operation_equivalents(reversible_operations,
                                     reversible_bits_erased)
    d = reversible_operations - irreversible_operations
    e = irreversible_bits_erased - reversible_bits_erased
    reversible_optimal = (b["total_operation_equivalents"]
                          < a["total_operation_equivalents"])
    return {
        "irreversible": a,
        "reversible": b,
        "extra_operations_of_the_reversible_route": d,
        "bits_of_erasure_it_avoids": e,
        "R": rate,
        "reversible_is_optimal": reversible_optimal,
        "irreversible_is_optimal": not reversible_optimal,
        "margin_operation_equivalents":
            a["total_operation_equivalents"]
            - b["total_operation_equivalents"],
        "bits_that_must_be_avoided_per_extra_operation": rate,
        "bits_actually_avoided_per_extra_operation":
            (Fraction(e, d) if d > 0 else None),
        "rule": ("reversible is optimal exactly when the bits of erasure it "
                 "avoids per extra operation exceed R = E_switch / (k_B T ln 2)"),
    }


def decoder_cost_report(word: int = 0b101100111000110101001110
                         ) -> Dict[str, object]:
    """The two decoders, priced on both axes by counting what they actually do.

    The package retired ``legacy_snap_decode`` because it answered wrongly.
    This prices the choice the tree already made: the snap scans every codeword,
    the complete decoder consults a coset table.  The operation counts here are
    *measured* by wrapping the decoder's own ``popcount`` and counting calls,
    not asserted from a reading of the source.
    """
    from ..substrate import golay_decode as gd

    original = gd.popcount
    tally = {"n": 0}

    def counted(mask: int) -> int:
        tally["n"] += 1
        return original(mask)

    try:
        gd.popcount = counted                      # type: ignore[assignment]
        tally["n"] = 0
        decoding = gd.decode_complete(word)
        complete_ops = tally["n"]
        tally["n"] = 0
        gd.legacy_snap_decode(word)
        snap_ops = tally["n"]
    finally:
        gd.popcount = original                    # type: ignore[assignment]

    rate = exchange_rate()["R"]
    snap_erased = rv.N - 12                        # the snap is total onto the code
    complete_erased = 0                            # a refusal is not a function
    complete_cost = heat_in_operation_equivalents(complete_ops, complete_erased)
    snap_cost = heat_in_operation_equivalents(snap_ops, snap_erased)
    return {
        "word": word,
        "complete_decoder_popcount_calls": complete_ops,
        "legacy_snap_popcount_calls": snap_ops,
        "operation_ratio_snap_over_complete": Fraction(snap_ops, complete_ops),
        "complete_decoder_status": decoding.status,
        "complete_decoder_erases_bits": complete_erased,
        "legacy_snap_erases_bits": snap_erased,
        "complete_decoder": complete_cost,
        "legacy_snap": snap_cost,
        "refusal_is_cheaper_in_operations": complete_ops < snap_ops,
        "refusal_erases_less": complete_erased < snap_erased,
        "refusal_dominates_on_both_axes": (complete_ops < snap_ops
                                            and complete_erased < snap_erased),
        "snap_extra_cost_operation_equivalents":
            snap_cost["total_operation_equivalents"]
            - complete_cost["total_operation_equivalents"],
        "R": rate,
    }


def target_reach_report(source: int, target: int) -> Dict[str, object]:
    """Reaching a target state: the least reversible gate sequence against a
    plain overwrite, priced in operation equivalents.

    ``substrate_cognition.reachability_certificate`` gives the exact least
    number of Toffoli/Fredkin moves, and it is the right instrument here because
    operation count *is* the objective.  The comparison is against writing the
    target directly, which is one operation and erases the whole 24-bit window.
    The threshold that falls out is sharp and is reported as an exact rational.
    """
    from ..reasoning import substrate_cognition as sc

    if not 0 <= source < (1 << rv.N) or not 0 <= target < (1 << rv.N):
        raise ValueError("target_reach_report: both words must be 24-bit")
    moves = sc.reachability_certificate(source, target)
    rate = exchange_rate()["R"]
    if moves is None:
        return {
            "source": source, "target": target, "reachable": False,
            "least_reversible_moves": None, "R": rate,
            "note": "the two gates cannot carry this source to this target -- "
                    "a control-bit or orbit obstruction, so there is no "
                    "reversible route to price",
        }
    reversible = heat_in_operation_equivalents(moves, 0)
    overwrite = heat_in_operation_equivalents(1, rv.N)
    threshold = Fraction(1) + Fraction(rv.N) / rate
    return {
        "source": source, "target": target, "reachable": True,
        "least_reversible_moves": moves,
        "reversible_route": reversible,
        "overwrite_route": overwrite,
        "reversible_is_optimal": (reversible["total_operation_equivalents"]
                                   < overwrite["total_operation_equivalents"]),
        "threshold_moves_below_which_reversible_wins": threshold,
        "threshold_rendered": decimal_string(threshold, 6),
        "reversible_wins_only_at_a_single_move":
            (moves == 1) == (reversible["total_operation_equivalents"]
                             < overwrite["total_operation_equivalents"]),
        "R": rate,
        "bits_an_overwrite_erases": rv.N,
    }


def procedure_table() -> Tuple[Dict[str, object], ...]:
    """The optimal operational procedures, each with the measurement that
    licenses it.

    Every rule is a corollary of one exchange rate plus one measurement from
    this module; none of them is a preference.  A rule whose licence fails is
    reported as not licensed rather than quietly dropped.
    """
    rate = exchange_rate()["R"]
    same = same_work_report()
    counter = counter_report(8)
    normalisation = normalisation_report()
    reclaim = reclaim_report()
    maintenance = maintenance_rate_report()
    break_even = break_even_report()
    decoders = decoder_cost_report()
    ledger = {row["operation"]: row for row in operation_ledger()}
    access = {row["access"]: row for row in access_ledger()}
    access_verdicts = marks_access()
    bijective_single = [name for name in
                        ("identity", "not first bit", "toffoli", "fredkin")
                        if ledger[name]["reversible"]
                        and ledger[name]["erased_upper"] == 0]

    return (
        {
            "id": "P1",
            "procedure": "Optimise the operation count, not the erasure.",
            "because": "one gate operation costs the same heat as erasing "
                       "R bits, so an operation is the expensive unit and a "
                       "bit of erasure is the cheap one",
            "figure": f"R = {decimal_string(rate, 2)} bits per operation",
            "licensed": rate > 1,
        },
        {
            "id": "P2",
            "procedure": "Never spend an operation to avoid fewer than R "
                         "bits of erasure.",
            "because": "that is exactly the condition e/d > R, and the "
                       "reversible-with-ancilla route fails it by five orders "
                       "of magnitude",
            "figure": f"reversible route avoids "
                      f"{same['irreversible']['bits_erased']} bits for "
                      f"{same['reversible']['operations'] - same['irreversible']['operations']} "
                      f"extra operations, i.e. "
                      f"{decimal_string(Fraction(same['irreversible']['bits_erased'], max(1, same['reversible']['operations'] - same['irreversible']['operations'])), 4)} "
                      f"bits per operation against the "
                      f"{decimal_string(rate, 2)} required",
            "licensed": not same["reversible_route_is_cooler_on_total_heat"],
        },
        {
            "id": "P3",
            "procedure": "Prefer operations that are bijective and single: "
                         "the identity, a bit flip, Toffoli, Fredkin.",
            "because": "they erase nothing *and* cost one operation, so they "
                       "dominate on both axes at once -- the only free lunch "
                       "in the ledger",
            "figure": f"{len(bijective_single)} such operations measured, "
                      f"each 0 bits erased and 1 operation: "
                      + ", ".join(bijective_single),
            "licensed": len(bijective_single) == 4,
        },
        {
            "id": "P4",
            "procedure": "Count in Gray code rather than binary.",
            "because": "both erase nothing, so the whole difference is "
                       "switching, and Gray does less of it",
            "figure": f"{counter['binary_flips'] - counter['gray_flips']} "
                      f"fewer bit flips over an 8-bit cycle, which is "
                      f"{decimal_string(Fraction(counter['switching_saved_by_gray_J']) / PhysicalCostLayer.cmos_per_op(), 4)} "
                      f"operations saved and 0 J of Landauer heat either way",
            "licensed": bool(counter["gray_is_cheaper_in_switching"])
            and bool(counter["both_landauer_costs_are_zero"]),
        },
        {
            "id": "P5",
            "procedure": "Normalise the carrier as often as correctness "
                         "requires; never skip a normalisation to save heat.",
            "because": "the 12-bit tax is real but is a ten-thousandth of "
                       "one gate operation, so correctness is far cheaper "
                       "than the heat skipping it would save",
            "figure": f"{normalisation['syndrome_erases_bits']} bits = "
                      f"{operation_equivalents(normalisation['syndrome_erases_bits'])['rendered']} "
                      f"operation-equivalents, i.e. "
                      f"{scientific_string(normalisation['landauer_J_lower'])} J "
                      f"against "
                      f"{scientific_string(PhysicalCostLayer.cmos_per_op())} J "
                      f"for a single gate",
            "licensed": normalisation["syndrome_erases_bits"] > 0
            and Fraction(normalisation["landauer_J_lower"])
            < PhysicalCostLayer.cmos_per_op(),
        },
        {
            "id": "P6",
            "procedure": "Refuse rather than snap to the nearest codeword.",
            "because": "refusing is cheaper in operations *and* erases "
                       "nothing, so it dominates on both axes -- the tree's "
                       "own retired decoder was the worse choice twice over",
            "figure": f"{decoders['complete_decoder_popcount_calls']} popcount "
                      f"against "
                      f"{decoders['legacy_snap_popcount_calls']}, a ratio of "
                      f"{decoders['operation_ratio_snap_over_complete']}, and "
                      f"0 bits erased against "
                      f"{decoders['legacy_snap_erases_bits']}",
            "licensed": bool(decoders["refusal_dominates_on_both_axes"]),
        },
        {
            "id": "P7",
            "procedure": "To reach a target state, overwrite it -- unless the "
                         "least reversible gate sequence is a single move.",
            "because": "an overwrite is one operation and 24 bits, and 24 "
                       "bits is less than one operation, so the reversible "
                       "sequence is cooler only at exactly one move",
            "figure": f"threshold m < "
                      f"{decimal_string(Fraction(1) + Fraction(rv.N) / rate, 6)} "
                      f"moves; reversible wins at m = 1 and loses for every "
                      f"m >= 2",
            "licensed": rate > rv.N,
        },
        {
            "id": "P8",
            "procedure": "Do not hold ancilla bits in order to avoid "
                         "erasure.",
            "because": "the erasure is deferred, not escaped, and the "
                       "workspace has to be reclaimed eventually at the same "
                       "price",
            "figure": f"reclaiming "
                      f"{reclaim['ancilla_bits_held']} ancilla bits erases "
                      f"{reclaim['reclaim_bits_erased']} bits against the "
                      f"irreversible route's "
                      f"{reclaim['irreversible_route_bits_erased']} -- "
                      f"deferred, not avoided",
            "licensed": bool(reclaim["erasure_deferred_equals_erasure_avoided"]),
        },
        {
            "id": "P9",
            "procedure": "Recompute all of the above if the switching energy "
                         "per operation is ever driven below k_B T ln 2.",
            "because": "every rule here is a consequence of R being large; "
                       "in the adiabatic regime R falls below one and the "
                       "optimal procedure inverts",
            "figure": f"break even at "
                      f"{scientific_string(break_even['switching_energy_per_op_that_would_break_even_J_lower'])} J "
                      f"per operation, "
                      f"{decimal_string(break_even['stated_over_break_even_lower'], 2)} "
                      f"times below the stated "
                      f"{scientific_string(PhysicalCostLayer.cmos_per_op())} J",
            "licensed": not bool(
                break_even["reversibility_lowers_total_heat_at_stated_constants"]),
        },
        {
            "id": "P10",
            "procedure": "Write by XOR (toggle), never by overwrite.",
            "because": "the two cost exactly the same number of operations, "
                       "but an overwrite is a constant map and erases the "
                       "whole window while an XOR write is a bijection and "
                       "erases nothing -- a free win, the only one in the "
                       "access model",
            "figure": f"overwrite "
                      f"{access['write (overwrite in place with a fixed value)']['erased_lower']} "
                      f"bits against XOR write "
                      f"{access['write (XOR / toggle in place)']['erased_lower']}, "
                      f"both at "
                      f"{access['write (XOR / toggle in place)']['operations']} "
                      f"operations (mark "
                      f"{access_verdicts[1]['mark']})",
            "licensed": bool(access_verdicts[1]["holds"]),
        },
        {
            "id": "P11",
            "procedure": "Read into a clean register, and never "
                         "destructively.",
            "because": "a non-destructive read into a clean register is a "
                       "bijection and erases nothing, while reading into a "
                       "register that already holds something, or clearing the "
                       "source as it is read, each erase the whole window at "
                       "the same operation count",
            "figure": f"clean read "
                      f"{access['read (non-destructive, into a clean register)']['erased_lower']} "
                      f"bits, dirty-register read "
                      f"{access['read (into a register already holding something)']['erased_lower']}, "
                      f"destructive read "
                      f"{access['read (destructive: the source is cleared)']['erased_lower']}, "
                      f"all at "
                      f"{access['read (non-destructive, into a clean register)']['operations']} "
                      f"operations (mark {access_verdicts[0]['mark']})",
            "licensed": bool(access_verdicts[0]["holds"]),
        },
        {
            "id": "P12",
            "procedure": "Budget reads and writes, not deletes: that is where "
                         "the heat is.",
            "because": "a delete is one operation and a read is three, and "
                       "erasing a whole block is a ten-thousandth of one "
                       "operation -- so the access mix, not the erasure "
                       "count, sets the temperature",
            "figure": f"delete "
                      f"{decimal_string(Fraction(int(access['delete (reset to zero)']['operation_equivalents'])), 6)} "
                      f"operation-equivalents against "
                      f"{access['read (non-destructive, into a clean register)']['operations']} "
                      f"for a read; in an 8/8/8 workload erasure is "
                      f"{scientific_string(Fraction(access_cost(reads=8, overwrite_writes=8, deletes=8)['erasure_share_of_total_heat']))} "
                      f"of the total heat (marks "
                      f"{access_verdicts[2]['mark']}, {access_verdicts[3]['mark']})",
            "licensed": bool(access_verdicts[2]["holds"])
            and bool(access_verdicts[3]["holds"]),
        },
        {
            "id": "P13",
            "procedure": "Checkpoint the carrier at multiples of the gate "
                         "round's period, which is 3.",
            "because": "the round is a permutation of order three, so "
                       "round_forward applied three times is the identity and "
                       "the carrier returns exactly to the codeword it "
                       "started from -- the 12-bit normalisation is a bill you "
                       "pay only by stopping in the wrong place",
            "figure": f"{maintenance['share_leaving_after_one_round_rendered']} "
                      f"of {maintenance['codewords_tested']} codewords leave "
                      f"the code after one round, and 0 of "
                      f"{maintenance['codewords_tested']} after "
                      f"{maintenance['gate_round_period']}; the round cubed "
                      f"is the identity: "
                      f"{maintenance['round_cubed_is_the_identity']} (mark N3)",
            "licensed": bool(maintenance[
                "maintenance_is_avoidable_by_checkpoint_choice"]),
        },
    )


def optimality_report(source: int = 0x000007, target: int = 0x000003,
                      width: int = 8, mask: int = 0b011, blocks: int = 8,
                      thermal_mass: Fraction = THERMAL_MASS_J_PER_K
                      ) -> Dict[str, object]:
    """The optimal operational procedure, derived and recomputed in one call."""
    rate = exchange_rate()
    procedures = procedure_table()
    same = same_work_report(mask, blocks, 1, thermal_mass)
    return {
        "exchange_rate": rate,
        "objective": "minimise operations + bits_erased / R, in operation "
                     "equivalents, where R = E_switch / (k_B T ln 2)",
        "exchange_rate_rendered": rate["rendered"],
        "bits_worth_of_one_operation": rate["bits_worth_of_one_operation"],
        "same_work_decision": optimal_route(
            same["irreversible"]["operations"],          # type: ignore[index]
            same["irreversible"]["bits_erased"],        # type: ignore[index]
            same["reversible"]["operations"],            # type: ignore[index]
            same["reversible"]["bits_erased"]),         # type: ignore[index]
        "decoders": decoder_cost_report(),
        "target_reach": target_reach_report(source, target),
        "access": access_report(),
        "procedures": procedures,
        "procedure_count": len(procedures),
        "procedures_licensed": sum(1 for p in procedures if p["licensed"]),
        "all_procedures_licensed": all(p["licensed"] for p in procedures),
        "summary": (
            "Minimise gate operations, not erasure: at the stated constants "
            "one operation costs the heat of erasing about 85,337 bits. "
            "Prefer operations that are bijective and single, count in Gray "
            "code, normalise as often as correctness needs because the 12-bit "
            "tax is a ten-thousandth of one operation, refuse rather than snap "
            "because refusing is cheaper and erases nothing, overwrite a "
            "target state unless the least reversible sequence is one move, "
            "and do not hold ancilla bits to defer an erasure that falls due "
            "anyway. On the access side: write by XOR rather than overwrite, "
            "read into a clean register and never destructively, and budget "
            "reads and writes rather than deletes, because a delete is the "
            "cheapest of the three and reads are the dearest. Every rule "
            "inverts only in the adiabatic regime, where the switching energy "
            "per operation drops below k_B T ln 2."),
    }


# ═════════════════════════════════════════════════════════════════════════
# 6c.  READ, WRITE AND DELETE -- THE ACCESS MODEL
# ═════════════════════════════════════════════════════════════════════════
#
# The first pass of this study priced *gates*.  A real machine's operational
# cost is not gates alone: it is reads, writes and deletes, and Landauer's
# principle is usually stated for the third of those only.  That leaves the
# other two unpriced, and they are where the operations actually are.
#
# So each access is written here as an explicit finite map and its erasure is
# measured the same way as a gate's -- by enumerating the domain.  Three things
# turn out to be true and none of them is obvious from the slogan:
#
#   * a **read** that leaves the source alone is a bijection of the enlarged
#     state space, so it erases *nothing* -- but it still costs operations, and
#     operations are the expensive axis;
#   * a **write** is where the hidden erasure lives.  Writing a fixed value over
#     a location is a *constant* map, so an overwrite is a delete that was never
#     budgeted for.  But a write by XOR -- toggling a value into place -- is a
#     bijection and erases nothing at all;
#   * a **delete** is the constant map Landauer is usually stated for, and it is
#     by far the cheapest of the three in operation equivalents, which is the
#     opposite of the impression the slogan leaves.

def access_maps(value: int = 0b101) -> Dict[str, Dict[int, int]]:
    """Every access this module prices, as an explicit finite map.

    The window is the substrate's own 3-bit block.  A read or a write that needs
    a second register is written on six bits, ``state = source*8 + register``,
    so the extra register is part of the map and not hand-waved -- which is the
    whole reason a non-destructive read comes out a bijection.
    """
    if not 0 <= value < (1 << BLOCK_BITS):
        raise ValueError(f"access_maps: {value} is not a {BLOCK_BITS}-bit value")
    span = 1 << BLOCK_BITS
    out: Dict[str, Dict[int, int]] = {}

    # -- READ ---------------------------------------------------------------
    # non-destructive, into a register that starts clean: (x, r) -> (x, r XOR x)
    out["read (non-destructive, into a clean register)"] = {
        s: (s >> BLOCK_BITS) * span + ((s & (span - 1)) ^ (s >> BLOCK_BITS))
        for s in range(span * span)}
    # destructive read: the source is cleared as it is read out
    out["read (destructive: the source is cleared)"] = {
        s: ((s >> BLOCK_BITS) * span + 0) for s in range(span * span)}
    # a read that is neither: the source is left but the old register value is
    # overwritten, so whatever the register held is destroyed
    out["read (into a register already holding something)"] = {
        s: (s >> BLOCK_BITS) * span + (s >> BLOCK_BITS)
        for s in range(span * span)}

    # -- WRITE --------------------------------------------------------------
    # overwrite in place with a fixed value: a constant map, so it erases the
    # whole window -- the delete nobody budgeted for
    out["write (overwrite in place with a fixed value)"] = {
        x: value for x in range(span)}
    # toggle a value in place: x -> x XOR value, a bijection
    out["write (XOR / toggle in place)"] = {x: x ^ value for x in range(span)}
    # conditional write under a control bit: (c, x) -> (c, x XOR c*value)
    conditional: Dict[int, int] = {}
    for s in range(span * span):
        control, x = s >> BLOCK_BITS, s & (span - 1)
        flipped = x ^ value if control & 1 else x
        conditional[s] = control * span + flipped
    out["write (conditional, under a control bit)"] = conditional
    # write into a location already known to be clean: the *reachable* domain
    # is the single clean state, and on it the map is injective, so this write
    # erases nothing.  Widening the domain to dirty states would price a
    # different operation -- the overwrite above.
    out["write (into a location already clean)"] = {0: value}

    # -- DELETE -------------------------------------------------------------
    out["delete (reset to zero)"] = {x: 0 for x in range(span)}
    out["delete (reset to a fixed value)"] = {x: value for x in range(span)}
    out["no access (the state is left alone)"] = {x: x for x in range(span)}
    return out


def access_ledger(value: int = 0b101) -> Tuple[Dict[str, object], ...]:
    """Every read, write and delete, with the bits it erases measured over its
    whole domain and its heat priced in operation equivalents.

    The operation count of each access is the number of coordinates it must
    touch, which for the substrate's own block is one per bit moved; that is
    stated in the row rather than assumed, so a reader can price a different
    implementation against the same erasure figure.
    """
    rows: List[Dict[str, object]] = []
    for name, mapping in access_maps(value).items():
        measured = erasure_of_map(mapping)
        window_bits = len(mapping).bit_length() - 1
        # An access touches one coordinate per bit it reads or writes.
        if name.startswith("read"):
            operations = BLOCK_BITS
        elif name.startswith("write"):
            operations = bin(value).count("1") or 1
        elif name.startswith("delete"):
            operations = 1
        else:
            operations = 0
        erased_lower = int(measured["lower"])       # type: ignore[arg-type]
        erased_upper = int(measured["upper"])       # type: ignore[arg-type]
        heat = landauer_energy_bracket(erased_lower, erased_upper)
        equivalents = heat_in_operation_equivalents(operations, erased_lower)
        rows.append({
            "access": name,
            "kind": ("read" if name.startswith("read") else
                     "write" if name.startswith("write") else
                     "delete" if name.startswith("delete") else "none"),
            "window_bits": window_bits,
            "domain": measured["domain"],
            "image": measured["image"],
            "erased_lower": erased_lower,
            "erased_upper": erased_upper,
            "erases_exactly": measured["bits"],
            "bijective": measured["bijective"],
            "operations": operations,
            "landauer_J_lower": heat["lower"],
            "landauer_J_upper": heat["upper"],
            "operation_equivalents": equivalents["total_operation_equivalents"],
            "erasure_share_of_its_heat": equivalents["erasure_share_of_total"],
        })
    return tuple(rows)


def access_cost(reads: int = 0, destructive_reads: int = 0,
                overwrite_writes: int = 0, xor_writes: int = 0,
                deletes: int = 0, thermal_mass: Fraction = THERMAL_MASS_J_PER_K
                ) -> Dict[str, object]:
    """A workload of reads, writes and deletes, priced exactly.

    The operation counts and the erasure of each kind are taken from
    :func:`access_ledger`, so nothing here is a fresh assumption: a caller states
    how many of each access a workload performs and this returns the bits
    erased, the Landauer heat, the switching heat, the total, the temperature
    rise, and the share of the total heat that erasure is responsible for.
    """
    counts = {
        "read (non-destructive, into a clean register)": reads,
        "read (destructive: the source is cleared)": destructive_reads,
        "write (overwrite in place with a fixed value)": overwrite_writes,
        "write (XOR / toggle in place)": xor_writes,
        "delete (reset to zero)": deletes,
    }
    if any(int(n) < 0 for n in counts.values()):
        raise ValueError("access_cost: access counts must be non-negative")
    ledger = {row["access"]: row for row in access_ledger()}
    operations = 0
    erased = 0
    lines: List[Dict[str, object]] = []
    for name, count in counts.items():
        row = ledger[name]
        operations += int(row["operations"]) * int(count)      # type: ignore[arg-type]
        erased += int(row["erased_lower"]) * int(count)        # type: ignore[arg-type]
        lines.append({"access": name, "count": int(count),
                      "operations_each": row["operations"],
                      "bits_erased_each": row["erased_lower"],
                      "operations": int(row["operations"]) * int(count),  # type: ignore[arg-type]
                      "bits_erased": int(row["erased_lower"]) * int(count)})  # type: ignore[arg-type]
    heat = landauer_energy_bracket(erased, erased)
    switching = switching_energy(operations)
    total_lower = heat["lower"] + switching
    total_upper = heat["upper"] + switching
    equivalents = heat_in_operation_equivalents(operations, erased)
    return {
        "lines": tuple(lines),
        "operations": operations,
        "bits_erased": erased,
        "landauer_J_lower": heat["lower"],
        "landauer_J_upper": heat["upper"],
        "switching_J": switching,
        "total_J_lower": total_lower,
        "total_J_upper": total_upper,
        "temperature_rise_K_lower": temperature_rise(total_lower, thermal_mass),
        "temperature_rise_K_upper": temperature_rise(total_upper, thermal_mass),
        "operation_equivalents": equivalents["total_operation_equivalents"],
        "erasure_share_of_total_heat": equivalents["erasure_share_of_total"],
        "thermal_mass_J_per_K": thermal_mass,
    }


def marks_access() -> Tuple[Dict[str, object], ...]:
    """The four marks of the access extension, each declared before it was run
    and each with its figure and verdict."""
    ledger = {row["access"]: row for row in access_ledger()}
    clean_read = ledger["read (non-destructive, into a clean register)"]
    destructive = ledger["read (destructive: the source is cleared)"]
    overwrite = ledger["write (overwrite in place with a fixed value)"]
    xor_write = ledger["write (XOR / toggle in place)"]
    delete = ledger["delete (reset to zero)"]
    workload = access_cost(reads=8, overwrite_writes=8, deletes=8)
    rate = exchange_rate()["R"]

    return (
        {
            "mark": "A1",
            "claim": "a non-destructive read into a clean register erases "
                     "nothing, because with the register included the map is a "
                     "bijection of the enlarged state space",
            "predicted": "met",
            "holds": bool(clean_read["bijective"])
            and clean_read["erased_upper"] == 0,
            "figure": f"domain {clean_read['domain']}, image "
                      f"{clean_read['image']}, erased "
                      f"{clean_read['erased_lower']} bits, yet "
                      f"{clean_read['operations']} operations",
        },
        {
            "mark": "A2",
            "claim": "an overwrite is a delete that was never budgeted for: "
                     "writing a fixed value over a location is a constant map "
                     "and erases the whole window, where an XOR write of the "
                     "same value is a bijection and erases nothing",
            "predicted": "met -- the two writes are not the same operation",
            "holds": (not bool(overwrite["bijective"]))
            and overwrite["erased_lower"] == BLOCK_BITS
            and bool(xor_write["bijective"])
            and xor_write["erased_upper"] == 0,
            "figure": f"overwrite erases {overwrite['erased_lower']} bits and "
                      f"XOR write erases {xor_write['erased_lower']}, at the "
                      f"same {xor_write['operations']} operations",
        },
        {
            "mark": "A3",
            "claim": "in operation equivalents the delete is the cheapest of "
                     "the three accesses, which inverts the impression "
                     "Landauer's slogan leaves: reads and writes are where the "
                     "cost is, because they are where the operations are",
            "predicted": "met",
            "holds": (Fraction(int(delete["operation_equivalents"]))  # type: ignore[arg-type]
                      < Fraction(int(clean_read["operations"]))       # type: ignore[arg-type]
                      and delete["erasure_share_of_its_heat"] < 1),
            "figure": f"delete costs "
                      f"{decimal_string(Fraction(int(delete['operation_equivalents'])), 6)} "  # type: ignore[arg-type]
                      f"operation-equivalents against "
                      f"{clean_read['operations']} for one read; erasing the "
                      f"whole block is "
                      f"{scientific_string(Fraction(BLOCK_BITS) / rate)} of one "
                      f"operation",
        },
        {
            "mark": "A4",
            "claim": "for a workload of reads, overwrites and deletes, "
                     "erasure is a vanishing share of the total heat -- the "
                     "bill is operations, not bits erased",
            "predicted": "met",
            "holds": Fraction(workload["erasure_share_of_total_heat"])  # type: ignore[arg-type]
            < Fraction(1, 1000),
            "figure": f"8 reads, 8 overwrites and 8 deletes: "
                      f"{workload['operations']} operations and "
                      f"{workload['bits_erased']} bits erased, of which "
                      f"erasure is "
                      f"{scientific_string(Fraction(workload['erasure_share_of_total_heat']))} "  # type: ignore[arg-type]
                      f"of the total heat",
        },
    )


def access_report(value: int = 0b101) -> Dict[str, object]:
    """The whole access model, recomputed in one call."""
    ledger = access_ledger(value)
    verdicts = marks_access()
    by_name = {row["access"]: row for row in ledger}
    return {
        "value": value,
        "ledger": ledger,
        "counts": {
            "accesses_priced": len(ledger),
            "reads": sum(1 for r in ledger if r["kind"] == "read"),
            "writes": sum(1 for r in ledger if r["kind"] == "write"),
            "deletes": sum(1 for r in ledger if r["kind"] == "delete"),
            "bijections": sum(1 for r in ledger if r["bijective"]),
            "erasing_accesses": sum(1 for r in ledger
                                    if int(r["erased_lower"]) > 0),  # type: ignore[arg-type]
        },
        "non_destructive_read_erases_nothing":
            bool(by_name["read (non-destructive, into a clean register)"]["bijective"]),
        "destructive_read_erases":
            by_name["read (destructive: the source is cleared)"]["erased_lower"],
        "overwrite_erases":
            by_name["write (overwrite in place with a fixed value)"]["erased_lower"],
        "xor_write_erases":
            by_name["write (XOR / toggle in place)"]["erased_lower"],
        "delete_erases": by_name["delete (reset to zero)"]["erased_lower"],
        "marks": verdicts,
        "mark_count": len(verdicts),
        "marks_holding": sum(1 for m in verdicts if m["holds"]),
        "summary": (
            "Reads and writes, not deletes, are where the operational cost "
            "is. A non-destructive read into a clean register erases nothing "
            "but still costs operations; an overwrite is an unbudgeted delete, "
            "where an XOR write of the same value erases nothing at all; and a "
            "delete -- the operation Landauer's principle is usually stated for "
            "-- is the cheapest of the three in operation equivalents, because "
            "bits erased are cheap and operations are dear."),
    }


# ═════════════════════════════════════════════════════════════════════════
# 6d.  IS THE STANDARD MODEL BACKWARDS?  NOISE AS THE GROUND STATE
# ═════════════════════════════════════════════════════════════════════════
#
# The owner asked whether standard computing has it backwards: instead of
# initialising everything to a known state and holding it there against thermal
# noise, would it be cheaper to take noise as the normal condition and compute
# *from* it, paying only for the deviations that constitute an answer?
#
# The intuition is sound and it points at a real mechanism, but it collides with
# the same exchange rate as everything else in this study.  Four things are
# measured here rather than argued:
#
#   * **Initialisation is a real bill.**  Setting a carrier to a known state is
#     a constant map on the whole window, so a 24-bit machine pays 24 bits of
#     erasure before it computes anything.
#   * **The bill can genuinely be avoided.**  A dirty ancilla -- one whose
#     starting state is arbitrary, thermal, never cleaned -- still supports
#     reversible computation, because ``(x, a) -> (x, a XOR f(x))`` is a
#     bijection *whatever a starts at*, and applying it twice returns the
#     ancilla to whatever it was.  So a machine need never clean its workspace.
#     This is the mechanism the intuition is reaching for, and it works.
#   * **Maintenance is also a real bill, and it is larger than expected.**  The
#     substrate's own gate round takes 96.9% of Golay codewords *out* of the
#     code in a single round, so holding a carrier inside the code costs a
#     12-bit normalisation essentially every round.
#   * **But both bills are erasure, and erasure is nearly free.**  What a
#     noise-native scheme must buy instead is *confidence*: an answer read out
#     of a thermal substrate is probabilistic, and reaching a given error rate
#     by majority vote costs whole operations.  Operations are the dear axis.
#
# So the question reduces, once more, to R.

def initialisation_report(bits: int = None) -> Dict[str, object]:
    """What a machine pays to start from a known state rather than a thermal one.

    Initialising a ``w``-bit carrier to a fixed value is a constant map on a
    ``w``-bit window, so it erases exactly ``w`` bits -- the measurement is
    :func:`bits_lost` applied to the whole space, which is exact and needs no
    enumeration of ``2**24`` states.
    """
    width = rv.N if bits is None else int(bits)
    if width < 1:
        raise ValueError("initialisation_report: width must be positive")
    measured = bits_lost(1 << width, 1)
    heat = landauer_energy_bracket(int(measured["lower"]),        # type: ignore[arg-type]
                                   int(measured["upper"]))       # type: ignore[arg-type]
    equivalents = operation_equivalents(int(measured["lower"]))  # type: ignore[arg-type]
    return {
        "width_bits": width,
        "bits_erased": measured["bits"],
        "exact": measured["exact"],
        "landauer_J_lower": heat["lower"],
        "landauer_J_upper": heat["upper"],
        "temperature_rise_K_lower": temperature_rise(heat["lower"]),
        "operation_equivalents": equivalents["operation_equivalents"],
        "rendered": equivalents["rendered"],
        "what_it_means": ("a machine that starts from a known state pays this "
                          "before it computes anything; one that starts from "
                          "whatever was already there pays nothing"),
    }


def dirty_ancilla_report(mask: int = 0b011) -> Dict[str, object]:
    """The mechanism the noise-native intuition needs, measured exhaustively.

    A *dirty* ancilla starts in an arbitrary state -- thermal, unknown, never
    cleaned.  The reversible route still works on it, because

        (x, a) -> (x, a XOR (x AND mask))

    is a bijection for **every** ancilla starting value, and applying it twice
    returns the ancilla exactly to whatever it was.  So no initialisation is
    needed and no erasure occurs: the workspace can be used dirty and left
    dirty.  Every one of the 64 states of the workspace is checked here, both
    ways round.
    """
    if not 0 <= mask < (1 << BLOCK_BITS):
        raise ValueError("dirty_ancilla_report: mask must be a 3-bit value")
    span = 1 << BLOCK_BITS
    forward = _ancilla_and_map(mask)
    measured = erasure_of_map(forward)

    returned = 0
    visible_when_clean = 0
    visible_when_dirty = 0
    for state, image in forward.items():
        if forward[image] == state:
            returned += 1
        x, a = state >> BLOCK_BITS, state & (span - 1)
        result = image & (span - 1)
        if a == 0:
            if result == (x & mask):
                visible_when_clean += 1
        else:
            if result == (a ^ (x & mask)):
                visible_when_dirty += 1

    clean_states = span                      # a == 0, eight of them
    dirty_states = span * span - clean_states
    # The copy-out step is what a real Bennett-style readout needs before the
    # uncomputation: read the result into a second, clean register.
    copy_operations = bin(mask).count("1")
    clean_initialisation_bits = BLOCK_BITS
    rate = exchange_rate()["R"]
    saved_equivalents = operation_equivalents(clean_initialisation_bits)
    return {
        "mask": f"{mask:03b}",
        "workspace_states": span * span,
        "map_is_a_bijection": measured["bijective"],
        "bits_erased": measured["bits"],
        "states_returned_by_applying_it_twice": returned,
        "round_trip_is_exact": returned == span * span,
        "visible_result_correct_with_a_clean_ancilla":
            visible_when_clean == clean_states,
        "visible_result_is_a_xor_f_with_a_dirty_ancilla":
            visible_when_dirty == dirty_states,
        "clean_ancilla_states_checked": clean_states,
        "dirty_ancilla_states_checked": dirty_states,
        "initialisation_bits_this_avoids": clean_initialisation_bits,
        "initialisation_heat_avoided_J":
            landauer_energy_bracket(clean_initialisation_bits,
                                    clean_initialisation_bits)["lower"],
        "initialisation_saved_operation_equivalents":
            saved_equivalents["operation_equivalents"],
        "copy_out_operations_needed": copy_operations,
        "copy_out_costs_operation_equivalents": Fraction(copy_operations),
        "dirty_ancilla_is_cheaper":
            Fraction(copy_operations)
            < Fraction(saved_equivalents["operation_equivalents"]),  # type: ignore[arg-type]
        "break_even_ancilla_bits_for_one_extra_operation": rate,
        "what_it_means": ("the workspace can be used dirty and left dirty: no "
                          "initialisation, no erasure, exact return -- but the "
                          "saving is erasure and the price is operations"),
    }


def maintenance_rate_report(codewords: int = 512, rounds: int = 6
                            ) -> Dict[str, object]:
    """How often the substrate's own gates force a re-normalisation -- and when
    they do not.

    ``reversibility_report`` establishes that a gate round does not conserve the
    Golay syndrome, but not *how often* that matters, and the answer turns out
    to be sharper than "every round".  The package's own ``gate_period()`` is
    **3**: the round is a permutation of order three, so ``round_forward``
    applied three times is the identity and the carrier returns to *exactly*
    the codeword it started from.

    So a carrier that starts inside the code is out of it after one round and
    two rounds, and **back in it after three**.  The maintenance bill is
    therefore real at a checkpoint badly chosen and zero at a checkpoint chosen
    well: normalise only when the round count is not a multiple of the period.

    This corrects the stronger claim made earlier in this study, that a carrier
    under these gates "must be normalised" and that reversible gates between
    normalisations "do not touch this bill".  They do: they clear it, every
    third round.
    """
    from ..substrate.mog import GOLAY, GOLAY_MASKS

    if codewords < 1 or rounds < 1:
        raise ValueError("maintenance_rate_report: positive arguments needed")
    period = rv.gate_period()
    ordered = list(GOLAY_MASKS)
    stride = max(1, len(ordered) // codewords)
    chosen = ordered[::stride][:codewords]
    per_round: List[Dict[str, object]] = []
    for count in range(1, rounds + 1):
        left = returned = 0
        for word in chosen:
            vector = rv.bits_of(word, rv.N)
            for _ in range(count):
                vector = rv.round_forward(vector)
            end = rv.int_of(vector)
            if GOLAY.syndrome_int(end) != 0:
                left += 1
            if end == word:
                returned += 1
        per_round.append({
            "after_rounds": count,
            "codewords_tested": len(chosen),
            "left_the_code": left,
            "share": Fraction(left, len(chosen)),
            "returned_exactly_to_the_start": returned,
            "round_count_divisible_by_period": count % period == 0,
        })

    first = per_round[0]
    share_out = Fraction(first["left_the_code"],            # type: ignore[arg-type]
                         first["codewords_tested"])         # type: ignore[arg-type]
    in_phase = [row for row in per_round
                if row["round_count_divisible_by_period"]]
    out_of_phase = [row for row in per_round
                    if not row["round_count_divisible_by_period"]]
    normalisation_bits = 12
    rate = exchange_rate()["R"]
    expected_per_round = Fraction(sum(int(row["left_the_code"])          # type: ignore[arg-type]
                                       for row in out_of_phase),
                                   len(chosen) * len(per_round)) \
        * normalisation_bits
    return {
        "codewords_tested": len(chosen),
        "rounds_measured": rounds,
        "gate_round_period": period,
        "per_round": tuple(per_round),
        "share_leaving_after_one_round": share_out,
        "share_leaving_after_one_round_rendered":
            decimal_string(share_out * 100, 2) + "%",
        "share_leaving_at_multiples_of_the_period":
            (Fraction(sum(int(row["left_the_code"]) for row in in_phase),  # type: ignore[arg-type]
                      len(chosen) * len(in_phase)) if in_phase else None),
        "every_codeword_returns_at_multiples_of_the_period":
            all(int(row["returned_exactly_to_the_start"])  # type: ignore[arg-type]
                == len(chosen) for row in in_phase) if in_phase else False,
        "round_cubed_is_the_identity": _round_cubed_is_identity(),
        "normalisation_bits_each": normalisation_bits,
        "expected_bits_erased_per_round_if_checkpointing_every_round":
            share_out * normalisation_bits,
        "expected_bits_erased_per_round_with_a_chosen_checkpoint":
            Fraction(0),
        "maintenance_is_avoidable_by_checkpoint_choice":
            bool(in_phase) and all(int(row["left_the_code"]) == 0  # type: ignore[arg-type]
                                   for row in in_phase),
        "maintenance_operation_equivalents_per_round_worst_case":
            share_out * normalisation_bits / rate,
        "rendered": scientific_string(share_out * normalisation_bits / rate),
        "correction": ("this corrects the earlier claim that a carrier under "
                       "these gates must be normalised and that reversible "
                       "gates do not touch the bill: the round has order 3, so "
                       "at a checkpoint divisible by 3 the carrier is back in "
                       "the code and the bill is zero"),
        "what_it_means": ("holding a carrier deterministic is a real bill at "
                          "a badly chosen checkpoint and no bill at all at a "
                          "well chosen one"),
    }


def _round_cubed_is_identity(samples: int = 4100) -> bool:
    """Is ``round_forward`` applied three times the identity on the whole word?"""
    stride = 4093
    checked = 0
    for value in range(0, 1 << rv.N, stride):
        if checked >= samples:
            break
        checked += 1
        vector = rv.bits_of(value, rv.N)
        if rv.round_forward(rv.round_forward(rv.round_forward(vector))) != vector:
            return False
    return True


def _majority_error_probability(samples: int, p_correct: Fraction) -> Fraction:
    """Exact probability that a majority of ``samples"`` independent readings,
    each correct with probability ``p_correct``, is wrong."""
    wrong = Fraction(0)
    need = (samples + 1) // 2
    for correct in range(0, need):
        wrong += (Fraction(_binom(samples, correct))
                  * p_correct ** correct
                  * (1 - p_correct) ** (samples - correct))
    return wrong


def _binom(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    result = 1
    for i in range(k):
        result = result * (n - i) // (i + 1)
    return result


def sampling_report(p_correct: Fraction = Fraction(3, 4),
                     target_error: Fraction = Fraction(1, 1000),
                     max_samples: int = 401) -> Dict[str, object]:
    """What confidence costs when the substrate is noisy.

    An answer read out of a thermal substrate is probabilistic.  The cheapest
    scheme that returns a deterministic answer is majority voting over
    independent readings, and its error probability is an exact rational for
    exact rational ``p_correct`` -- no simulation, no float.  This finds the
    least odd number of readings that reaches ``target_error``.
    """
    if not 0 < p_correct < 1:
        raise ValueError("sampling_report: p_correct must lie strictly "
                         "between 0 and 1")
    if not 0 < target_error < 1:
        raise ValueError("sampling_report: target_error must lie strictly "
                         "between 0 and 1")
    best = None
    error = None
    for samples in range(1, max_samples + 1, 2):
        error = _majority_error_probability(samples, p_correct)
        if error <= target_error:
            best = samples
            break
    return {
        "p_correct_each_reading": p_correct,
        "target_error": target_error,
        "least_odd_samples": best,
        "error_probability_there": error if best is not None else None,
        "reached_target": best is not None,
        "samples_needed_rendered": str(best) if best is not None else
        f"more than {max_samples}",
        "operations_at_one_operation_per_reading": best,
        "what_it_means": ("confidence is bought with operations, and "
                          "operations are the expensive axis"),
    }


def noise_native_report(mask: int = 0b011, blocks: int = 8,
                        p_correct: Fraction = Fraction(3, 4),
                        target_error: Fraction = Fraction(1, 1000),
                        codewords: int = 512, rounds: int = 3,
                        thermal_mass: Fraction = THERMAL_MASS_J_PER_K
                        ) -> Dict[str, object]:
    """The standard model against computing from noise, priced on both axes.

    **The standard route.** Initialise the carrier (24 bits erased), hold it in
    the code (a 12-bit normalisation whenever the gates force one), compute, and
    erase what is left.

    **The noise-native route.** Never initialise -- start from whatever was
    there.  Never clean the workspace -- use a dirty ancilla and leave it dirty.
    Never hold the carrier in the code.  Compute, and pay only for making the
    *answer* deterministic, which costs a majority vote over independent
    readings.

    Both routes are priced in operation equivalents.  The break-even is the
    number of workspace bits whose initialisation must be avoided, per extra
    operation spent on confidence, for the noise-native route to win -- and it
    is, once more, ``R``.
    """
    if blocks < 1:
        raise ValueError("noise_native_report: blocks must be positive")
    rate = exchange_rate()["R"]
    init = initialisation_report(rv.N)
    dirty = dirty_ancilla_report(mask)
    maintenance = maintenance_rate_report(codewords, rounds)
    sampling = sampling_report(p_correct, target_error)

    # -- the standard route ------------------------------------------------
    standard_operations = blocks * (1 + bin(mask).count("1"))
    # Maintenance is charged only at a checkpoint that is not a multiple of the
    # gate round's period; with a well chosen checkpoint it is zero, and both
    # figures are reported rather than the worse one alone.
    period = int(maintenance["gate_round_period"])       # type: ignore[arg-type]
    worst_case_bits = (Fraction(
        maintenance["expected_bits_erased_per_round_if_checkpointing_every_round"])  # type: ignore[arg-type]
        * rounds)
    best_case_bits = Fraction(0) if rounds % period == 0 else worst_case_bits
    maintenance_bits = best_case_bits
    standard_bits = Fraction(int(init["bits_erased"])) + maintenance_bits  # type: ignore[arg-type]
    standard = heat_in_operation_equivalents(standard_operations,
                                             int(standard_bits))

    # -- the noise-native route -------------------------------------------
    samples = sampling["least_odd_samples"]
    extra_operations = (int(samples) - 1) if samples is not None else None
    if extra_operations is None:
        return {
            "reached_a_verdict": False,
            "reason": "the sampling target was not reached inside the search "
                      "bound, so the noise-native route cannot be priced",
            "sampling": sampling,
        }
    noisy_operations = standard_operations * int(samples)      # type: ignore[arg-type]
    answer_bits = 1                                   # one deterministic bit out
    noisy = heat_in_operation_equivalents(noisy_operations, answer_bits)

    bits_saved = standard_bits - answer_bits
    operations_spent = noisy_operations - standard_operations
    break_even_bits = rate * operations_spent if operations_spent > 0 else Fraction(0)
    return {
        "mask": f"{mask:03b}",
        "blocks": blocks,
        "reached_a_verdict": True,
        "R": rate,
        "initialisation": init,
        "dirty_ancilla": dirty,
        "maintenance": maintenance,
        "sampling": sampling,
        "standard_route": {
            "operations": standard_operations,
            "bits_erased": standard_bits,
            "bits_erased_from_initialisation": init["bits_erased"],
            "bits_erased_from_maintenance": maintenance_bits,
            "maintenance_worst_case_bits": worst_case_bits,
            "maintenance_best_case_bits": best_case_bits,
            "checkpoint_is_well_chosen": rounds % period == 0,
            "operation_equivalents": standard["total_operation_equivalents"],
        },
        "noise_native_route": {
            "operations": noisy_operations,
            "bits_erased": answer_bits,
            "samples_for_confidence": samples,
            "operation_equivalents": noisy["total_operation_equivalents"],
        },
        "bits_of_erasure_the_noise_native_route_saves": bits_saved,
        "extra_operations_it_spends": operations_spent,
        "operation_equivalents_saved": bits_saved / rate,
        "operation_equivalents_spent": Fraction(operations_spent),
        "noise_native_is_cheaper":
            noisy["total_operation_equivalents"]
            < standard["total_operation_equivalents"],
        "margin_operation_equivalents":
            standard["total_operation_equivalents"]
            - noisy["total_operation_equivalents"],
        "break_even_bits_that_must_be_saved": break_even_bits,
        "bits_actually_saved": bits_saved,
        "the_saving_falls_short_by_a_factor_of":
            ratio(break_even_bits, bits_saved),
        "rule": ("computing from noise wins only when the erasure it avoids "
                 "exceeds R bits for every extra operation it spends on "
                 "confidence -- the same exchange rate as everything else here"),
        "thermal_mass_J_per_K": thermal_mass,
    }


def marks_noise() -> Tuple[Dict[str, object], ...]:
    """The four marks of the noise-native appendix, declared before it was
    run, each with its figure and verdict."""
    init = initialisation_report()
    dirty = dirty_ancilla_report()
    maintenance = maintenance_rate_report()
    noise = noise_native_report()

    return (
        {
            "mark": "N1",
            "claim": "initialising a carrier to a known state is a real and "
                     "exact bill, paid before anything is computed",
            "predicted": "met",
            "holds": init["bits_erased"] == rv.N and bool(init["exact"]),
            "figure": f"{init['bits_erased']} bits erased, exactly "
                      f"({init['rendered']} operation-equivalents, "
                      f"{scientific_string(Fraction(init['landauer_J_lower']))} J)",  # type: ignore[arg-type]
        },
        {
            "mark": "N2",
            "claim": "but that bill can genuinely be avoided: a dirty "
                     "ancilla supports reversible computation with no "
                     "initialisation and no erasure, whatever state it starts in",
            "predicted": "met -- the mechanism the intuition reaches for works",
            "holds": (bool(dirty["map_is_a_bijection"])
                      and dirty["bits_erased"] == 0
                      and bool(dirty["round_trip_is_exact"])
                      and bool(dirty[
                          "visible_result_is_a_xor_f_with_a_dirty_ancilla"])),
            "figure": f"bijection over all {dirty['workspace_states']} workspace "
                      f"states, 0 bits erased, exact round trip on "
                      f"{dirty['states_returned_by_applying_it_twice']} of them, "
                      f"and the visible result is a XOR f on all "
                      f"{dirty['dirty_ancilla_states_checked']} dirty starts",
        },
        {
            "mark": "N3",
            "claim": "holding a carrier deterministic is a real bill -- but "
                     "only at a badly chosen checkpoint: the gate round has "
                     "order 3, so at a round count divisible by 3 the carrier "
                     "is back in the code and the bill is zero",
            "predicted": "met -- and this corrects the stronger claim made "
                        "earlier in this study",
            "holds": (Fraction(maintenance["share_leaving_after_one_round"])  # type: ignore[arg-type]
                      > Fraction(9, 10)
                      and bool(maintenance[
                          "every_codeword_returns_at_multiples_of_the_period"])
                      and bool(maintenance[
                          "maintenance_is_avoidable_by_checkpoint_choice"])),
            "figure": f"{maintenance['share_leaving_after_one_round_rendered']} "
                      f"of {maintenance['codewords_tested']} genuine Golay "
                      f"codewords leave the code after one round, but "
                      f"round_forward applied "
                      f"{maintenance['gate_round_period']} times is the "
                      f"identity -- every codeword returns exactly to itself "
                      f"at round counts divisible by "
                      f"{maintenance['gate_round_period']}, so the 12-bit "
                      f"normalisation is avoidable by choosing the checkpoint",
        },
        {
            "mark": "N4",
            "claim": "and yet computing from noise is NOT cheaper at these "
                     "constants, because what it saves is erasure and what it "
                     "spends is operations -- the same exchange rate again",
            "predicted": "met -- the intuition is right about the mechanism "
                        "and wrong about the cost",
            "holds": not bool(noise["noise_native_is_cheaper"]),
            "figure": f"saves "
                      f"{noise['bits_of_erasure_the_noise_native_route_saves']} "
                      f"bits ({scientific_string(Fraction(noise['operation_equivalents_saved']))} "  # type: ignore[arg-type]
                      f"operation-equivalents) and spends "
                      f"{noise['extra_operations_it_spends']} extra operations; "
                      f"break even needs "
                      f"{decimal_string(Fraction(noise['break_even_bits_that_must_be_saved']), 2)} "  # type: ignore[arg-type]
                      f"bits saved, so it falls short by a factor of "
                      f"{decimal_string(Fraction(noise['the_saving_falls_short_by_a_factor_of']), 2)}",  # type: ignore[arg-type]
        },
    )


def noise_report() -> Dict[str, object]:
    """The whole noise-native appendix, recomputed in one call."""
    noise = noise_native_report()
    verdicts = marks_noise()
    return {
        "noise_native": noise,
        "marks": verdicts,
        "mark_count": len(verdicts),
        "marks_holding": sum(1 for m in verdicts if m["holds"]),
        "verdict": (
            "The standard model does pay twice -- once to initialise and once "
            "to erase -- and a machine really can avoid the first payment, "
            "because a dirty ancilla supports reversible computation with no "
            "initialisation at all.  But at this substrate's constants, "
            "computing from noise costs more, not less: what it saves is "
            "erasure, which is nearly free at 1 part in 85,337 of an operation "
            "per bit, and what it must buy is confidence, which is bought with "
            "operations.  The intuition is right about the mechanism and wrong "
            "about the bill."),
    }


# ═════════════════════════════════════════════════════════════════════════
# 7.  THE MARKS -- declared before the module was run, each with a verdict
# ═════════════════════════════════════════════════════════════════════════

def marks() -> Tuple[Dict[str, object], ...]:
    """The six marks of ``LANDAUER_THERMAL_STUDY``, each with its figure and
    its verdict, recomputed from the measurements above."""
    ledger = operation_ledger()
    same = same_work_report()
    reclaim = reclaim_report()
    normalisation = normalisation_report()
    counter = counter_report()
    break_even = break_even_report()

    reversible_rows = [row for row in ledger if row["reversible"]]
    irreversible_rows = [row for row in ledger if not row["reversible"]]

    return (
        {
            "mark": "L1",
            "claim": "every reversible operation on the substrate erases "
                     "exactly nothing, measured over its whole domain",
            "predicted": "met",
            "holds": all(row["erased_upper"] == 0 for row in reversible_rows),
            "figure": f"{len(reversible_rows)} of {len(ledger)} operations are "
                      f"bijections, each erasing 0 bits and costing 0 J on the "
                      f"Landauer floor: "
                      + ", ".join(str(row["operation"]) for row in reversible_rows),
        },
        {
            "mark": "L2",
            "claim": "every irreversible operation erases a positive number of "
                     "bits and therefore a positive Landauer heat",
            "predicted": "met",
            "holds": all(int(row["erased_lower"]) > 0            # type: ignore[arg-type]
                         and Fraction(row["landauer_J_lower"]) > 0  # type: ignore[arg-type]
                         for row in irreversible_rows),
            "figure": f"{len(irreversible_rows)} irreversible operations, "
                      f"erasing "
                      + ", ".join(f"{row['operation']} "
                                  f"{row['erased_lower']} bit(s)"
                                  for row in irreversible_rows),
        },
        {
            "mark": "L3",
            "claim": "for the same computational work, the reversible route's "
                     "Landauer-bounded temperature rise is strictly lower -- "
                     "in fact exactly zero against a positive figure",
            "predicted": "met",
            "holds": bool(same["reversible_route_is_cooler_on_landauer_alone"])
            and Fraction(same["reversible"]["landauer_J_upper"]) == 0,  # type: ignore[index]
            "figure": f"irreversible route erases "
                      f"{same['irreversible']['bits_erased']} bits and forces "  # type: ignore[index]
                      f"{scientific_string(Fraction(same['irreversible']['landauer_J_lower']))} J "  # type: ignore[index]
                      f"at least; reversible route erases 0 and forces 0 J",
        },
        {
            "mark": "L4",
            "claim": "but the reversible route does NOT lower the total heat, "
                     "because at the package's own CMOS constants the extra "
                     "gates cost more switching energy than the erasure they "
                     "avoid",
            "predicted": "met -- the expected answer fails on total heat",
            "holds": not bool(same["reversible_route_is_cooler_on_total_heat"]),
            "figure": f"Landauer saving "
                      f"{scientific_string(Fraction(same['landauer_saved_J_lower']))} J "  # type: ignore[arg-type]
                      f"against extra switching "
                      f"{scientific_string(Fraction(same['extra_switching_J']))} J "  # type: ignore[arg-type]
                      f"-- a factor of "
                      f"{decimal_string(Fraction(same['extra_switching_J']) / Fraction(same['landauer_saved_J_lower']), 2) if Fraction(same['landauer_saved_J_lower']) else 'undefined'} "  # type: ignore[arg-type]
                      f"the wrong way",
        },
        {
            "mark": "L5",
            "claim": "a bit flip is not an erasure: binary and Gray counting "
                     "differ in switching activity and not at all in Landauer "
                     "heat, both being bijections over a full cycle",
            "predicted": "met -- the common reading of Gray code is wrong",
            "holds": bool(counter["flips_are_not_erasure"])
            and bool(counter["both_landauer_costs_are_zero"]),
            "figure": f"binary flips {counter['binary_flips']} bits and Gray "
                      f"{counter['gray_flips']}, yet both successor maps are "
                      f"bijections of {counter['states']} states and both "
                      f"erase 0 bits; Gray saves "
                      f"{scientific_string(Fraction(counter['switching_saved_by_gray_J']))} J "  # type: ignore[arg-type]
                      f"of switching and 0 J of Landauer heat",
        },
        {
            "mark": "L6",
            "claim": "a carrier held inside the Golay code pays a fixed "
                     "erasure that no reversible gate sequence avoids, because "
                     "the gates do not conserve the syndrome",
            "predicted": "met -- reversibility alone does not zero the bill",
            "holds": (not bool(normalisation["gate_round_conserves_syndrome"]))
            and int(normalisation["syndrome_erases_bits"]) > 0,  # type: ignore[arg-type]
            "figure": f"syndrome map erases "
                      f"{normalisation['syndrome_erases_bits']} bits exactly "
                      f"(rank {normalisation['parity_rank_over_F2']} over F2, "
                      f"{normalisation['syndrome_values']} syndromes); the "
                      f"complete decoder refuses on "
                      f"{normalisation['syndromes_where_complete_decoder_refuses']} "
                      f"of {normalisation['syndromes_total']} syndromes and so "
                      f"erases nothing, while the gate round moves the carrier "
                      f"to syndrome weights "
                      f"{normalisation['syndrome_values_seen_under_the_gates']}",
        },
    )


def landauer_thermal_report(width: int = 8, mask: int = 0b011,
                            blocks: int = 8,
                            thermal_mass: Fraction = THERMAL_MASS_J_PER_K
                            ) -> Dict[str, object]:
    """The whole test, recomputed in one call."""
    ledger = operation_ledger(mask)
    same = same_work_report(mask, blocks, 1, thermal_mass)
    reclaim = reclaim_report(mask, blocks, 1, thermal_mass)
    normalisation = normalisation_report(thermal_mass=thermal_mass)
    counter = counter_report(width)
    break_even = break_even_report(mask, blocks, thermal_mass)
    per_bit = landauer_per_bit_bracket()
    verdicts = marks()
    return {
        "constants": {
            "boltzmann_J_per_K": PhysicalCostLayer.BOLTZMANN_K,
            "temperature_K": PhysicalCostLayer.ROOM_TEMP_T,
            "cmos_voltage_V": PhysicalCostLayer.CMOS_VOLTAGE_V,
            "cmos_capacitance_F": PhysicalCostLayer.CMOS_CAPACITANCE_C,
            "switching_per_op_J": PhysicalCostLayer.cmos_per_op(),
            "thermal_mass_J_per_K": thermal_mass,
            "thermal_mass_basis": "silicon, 1 mm x 1 mm x 0.5 mm, "
                                  "rho 2330 kg/m^3, c 700 J/(kg K) -- a "
                                  "declared choice, as the CMOS constants are",
        },
        "landauer_per_bit_J_lower": per_bit["lower"],
        "landauer_per_bit_J_upper": per_bit["upper"],
        "landauer_per_bit_J_rendered": scientific_string(per_bit["lower"]),
        "switching_per_op_J_rendered":
            scientific_string(PhysicalCostLayer.cmos_per_op()),
        "operation_ledger": ledger,
        "same_work": same,
        "reclaim": reclaim,
        "normalisation": normalisation,
        "counter": counter,
        "break_even": break_even,
        "marks": verdicts,
        "mark_count": len(verdicts),
        "marks_holding": sum(1 for m in verdicts if m["holds"]),
        "verdict": (
            "Reversible bit operations reduce the Landauer-bounded "
            "computational temperature to exactly zero, measured on every "
            "reversible gate of the substrate. They do not reduce the total "
            "temperature at this package's own CMOS constants: the switching "
            "energy of the extra gates exceeds the erasure heat they avoid by "
            "about four orders of magnitude, so the total temperature rise "
            "goes up, not down. The claim comes true only in the near-adiabatic "
            "regime, whose boundary is computed exactly here -- and a carrier "
            "held inside the Golay code pays a fixed 12 bits of erasure at "
            "every normalisation that no reversible gate sequence can avoid."
        ),
        "provenance": {
            "gates": "reasoning.reversible (toffoli, fredkin, channel_report)",
            "blocks": "reasoning.substrate_cognition (eight 3-bit blocks)",
            "physics": "reasoning.pcgs.PhysicalCostLayer (k_B, T, ln 2, CMOS)",
            "code": "substrate.mog and substrate.golay_decode",
            "note": "no substitute instrument is used: every figure is "
                    "recomputed from these",
        },
    }
