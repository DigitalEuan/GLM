"""Exact thermodynamic cost and temperature-change model of computing.

Created 30 December 2026 (Phase 507, temperature and computing cost), beside
the physical cost layer in ``reasoning.pcgs``.  That layer prices a whole
model at a fixed room temperature with one switch energy and one erased-bit
count.  This module prices the operations themselves and lets the hardware
warm up as it runs.

Last altered 30 December 2026 (Phase 510): the hardware can hold one base
switch energy per operation, and calibration can solve each operation's switch
energy from its own measured heat.

The model has four declared parts, all exact :class:`fractions.Fraction`:

* The temperature-change law ``heat = mass x specific heat x temperature
  change`` gives a heat capacity ``mass x specific heat`` in J/K.  The same
  law gives the temperature rise ``heat / heat capacity`` after each
  operation; a zero heat capacity is refused.
* Every operation has two costs.  The Landauer part is ``erased bits x k_B x
  T x ln 2`` at the current temperature, with the lower bound on ``ln 2``
  taken from ``pcgs.PhysicalCostLayer``.  The switching part is a number of
  switch units times the current switch energy.  Read, XOR and Refuse erase
  no bits; Write and Erase erase one bit per bit written or erased.  All five
  operations have a positive switching cost, so Read, XOR and Refuse are
  never free.
* The hardware is dynamic.  Its switch energy rises with temperature by a
  declared non-negative coefficient per kelvin from a declared reference
  temperature.  Each operation heats the hardware, which raises the cost of
  the next operation.  This is a declared linear model, not a measurement of
  a named chip.
* Calibration compares a measured heat with the Landauer floor and solves for
  the switch energy per switch unit, so a measured machine can be brought
  onto the model.  One measurement can solve a single shared switch energy,
  or one measurement per operation can solve one switch energy for each
  operation when measured operation costs differ.  A measurement below the
  Landauer floor is refused.

No float is built anywhere.  The constants reused from ``pcgs`` are exact
choices, and the hardware parameters are stated model inputs.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
from typing import Any, Dict, Iterable, List, Tuple

from .pcgs import PhysicalCostLayer

READ = "read"
WRITE = "write"
ERASE = "erase"
XOR = "xor"
REFUSE = "refuse"
OPERATIONS = (READ, WRITE, ERASE, XOR, REFUSE)


def _exact(value: Any, name: str) -> Fraction:
    """Return an exact Fraction, refusing a float or bool."""
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(f"{name} must be an int or Fraction")
    return Fraction(value)


def heat_capacity(mass: Any, specific_heat: Any) -> Fraction:
    """Return ``mass x specific heat`` in J/K, exactly."""
    mass_q = _exact(mass, "mass")
    specific_q = _exact(specific_heat, "specific heat")
    if mass_q < 0:
        raise ValueError("mass must not be negative")
    if specific_q < 0:
        raise ValueError("specific heat must not be negative")
    return mass_q * specific_q


def temperature_change(heat: Any, mass: Any, specific_heat: Any) -> Fraction:
    """Return ``heat / (mass x specific heat)`` in K, exactly.

    A zero heat capacity is refused before the division.
    """
    heat_q = _exact(heat, "heat")
    capacity = heat_capacity(mass, specific_heat)
    if capacity == 0:
        raise ValueError(
            "the heat capacity is zero, so no temperature change is defined")
    return heat_q / capacity


def heat_for_change(mass: Any, specific_heat: Any, change: Any) -> Fraction:
    """Return ``mass x specific heat x temperature change`` in J, exactly."""
    change_q = _exact(change, "temperature change")
    return heat_capacity(mass, specific_heat) * change_q


def landauer_per_bit(temperature: Any = PhysicalCostLayer.ROOM_TEMP_T) -> Fraction:
    """Return ``k_B x T x ln 2`` in J per erased bit, using the lower ln 2."""
    temperature_q = _exact(temperature, "temperature")
    if temperature_q <= 0:
        raise ValueError("temperature must be positive")
    return (PhysicalCostLayer.BOLTZMANN_K * temperature_q
            * PhysicalCostLayer.ln2_lower_fast(64))


def _op_name(operation: str) -> str:
    if not isinstance(operation, str):
        raise TypeError("operation must be a string")
    name = operation.strip().lower()
    if name not in OPERATIONS:
        raise ValueError(
            f"unknown operation {operation!r}; expected one of "
            + ", ".join(OPERATIONS))
    return name


def _operation_energies(value: Any) -> Tuple[Tuple[str, Fraction], ...]:
    """Normalise declared per-operation base switch energies to a sorted tuple."""
    if value is None:
        return ()
    if isinstance(value, dict):
        items = list(value.items())
    elif isinstance(value, (tuple, list)):
        items = list(value)
    else:
        raise TypeError(
            "operation_switch_energies must be a mapping or a sequence "
            "of pairs")
    seen: Dict[str, Fraction] = {}
    for item in items:
        if not isinstance(item, (tuple, list)) or len(item) != 2:
            raise ValueError(
                "each operation switch energy must be an (operation, energy) "
                "pair")
        name = _op_name(item[0])
        energy = _exact(item[1], f"switch energy for {name}")
        if energy <= 0:
            raise ValueError(f"the switch energy for {name} must be positive")
        if name in seen:
            raise ValueError(f"the switch energy for {name} is declared twice")
        seen[name] = energy
    return tuple(sorted(seen.items()))


def erased_bits(operation: str, bits: int = 1,
                changed_bits: int | None = None) -> int:
    """Return the bits erased by one operation.

    Read, XOR and Refuse erase none.  Erase erases every bit.  Write erases
    every bit it overwrites by default; passing ``changed_bits`` charges only
    the bits whose old value is lost.
    """
    name = _op_name(operation)
    if isinstance(bits, bool) or not isinstance(bits, int) or bits < 1:
        raise ValueError("bits must be a positive integer")
    if name in (READ, XOR, REFUSE):
        if changed_bits is not None:
            raise ValueError(f"{name} takes no changed_bits")
        return 0
    if name == ERASE:
        if changed_bits is not None:
            raise ValueError("erase takes no changed_bits")
        return bits
    if changed_bits is None:
        return bits
    if isinstance(changed_bits, bool) or not isinstance(changed_bits, int):
        raise TypeError("changed_bits must be an int")
    if not 0 <= changed_bits <= bits:
        raise ValueError("changed_bits must be between 0 and bits")
    return changed_bits


def switch_units(operation: str, bits: int = 1) -> int:
    """Return the switch units charged for one operation.

    Read, Write, Erase and XOR charge one unit per bit.  Refuse charges one
    control-check unit, because a refusal checks a precondition and returns.
    """
    name = _op_name(operation)
    if isinstance(bits, bool) or not isinstance(bits, int) or bits < 1:
        raise ValueError("bits must be a positive integer")
    return 1 if name == REFUSE else bits


@dataclass(frozen=True)
class Hardware:
    """A declared hardware state and its exact cost parameters.

    All parameters are model inputs, not measurements of a named machine.
    ``switch_energy`` is joules per switch unit at ``reference_temperature``.
    ``dynamic_per_kelvin`` is the fractional rise in switch energy per kelvin.
    """

    temperature: Fraction = PhysicalCostLayer.ROOM_TEMP_T
    heat_capacity: Fraction = Fraction(1)
    switch_energy: Fraction = PhysicalCostLayer.cmos_per_op()
    dynamic_per_kelvin: Fraction = Fraction(0)
    reference_temperature: Fraction = PhysicalCostLayer.ROOM_TEMP_T
    operation_switch_energies: Any = ()

    def __post_init__(self) -> None:
        temperature = _exact(self.temperature, "temperature")
        capacity = _exact(self.heat_capacity, "heat_capacity")
        switch = _exact(self.switch_energy, "switch_energy")
        dynamic = _exact(self.dynamic_per_kelvin, "dynamic_per_kelvin")
        reference = _exact(self.reference_temperature,
                           "reference_temperature")
        if temperature <= 0:
            raise ValueError("temperature must be positive")
        if reference <= 0:
            raise ValueError("reference_temperature must be positive")
        if capacity <= 0:
            raise ValueError(
                "the heat capacity is zero or negative, so no temperature "
                "change is defined")
        if switch <= 0:
            raise ValueError("switch_energy must be positive")
        if dynamic < 0:
            raise ValueError("dynamic_per_kelvin must not be negative")
        object.__setattr__(self, "temperature", temperature)
        object.__setattr__(self, "heat_capacity", capacity)
        object.__setattr__(self, "switch_energy", switch)
        object.__setattr__(self, "dynamic_per_kelvin", dynamic)
        object.__setattr__(self, "reference_temperature", reference)
        object.__setattr__(self, "operation_switch_energies",
                           _operation_energies(self.operation_switch_energies))

    def switch_energy_for(self, operation: str) -> Fraction:
        """Return this hardware's base switch energy per unit for an operation."""
        name = _op_name(operation)
        for op, energy in self.operation_switch_energies:
            if op == name:
                return energy
        return self.switch_energy

    def switch_energy_at(self, temperature: Any,
                         operation: str | None = None) -> Fraction:
        """Return the switch energy in J at a given temperature.

        With an operation, a declared per-operation base energy is used;
        otherwise the shared base switch energy is used.
        """
        temperature_q = _exact(temperature, "temperature")
        if temperature_q <= 0:
            raise ValueError("temperature must be positive")
        base = (self.switch_energy if operation is None
                else self.switch_energy_for(operation))
        factor = (Fraction(1)
                  + self.dynamic_per_kelvin
                  * (temperature_q - self.reference_temperature))
        if factor <= 0:
            raise ValueError(
                "the dynamic factor is not positive at this temperature")
        return base * factor


def operation_cost(hardware: Hardware, operation: str, bits: int = 1,
                   changed_bits: int | None = None) -> Dict[str, Any]:
    """Return the exact cost of one operation at the hardware temperature."""
    if not isinstance(hardware, Hardware):
        raise TypeError("hardware must be a Hardware")
    name = _op_name(operation)
    erased = erased_bits(name, bits, changed_bits)
    units = switch_units(name, bits)
    temperature = hardware.temperature
    switch_energy = hardware.switch_energy_at(temperature, name)
    landauer = erased * landauer_per_bit(temperature)
    switch = units * switch_energy
    return {
        "operation": name,
        "bits": bits,
        "erased_bits": erased,
        "switch_units": units,
        "temperature": temperature,
        "switch_energy": switch_energy,
        "landauer_heat": landauer,
        "switch_heat": switch,
        "heat": landauer + switch,
    }


def apply_operation(
    hardware: Hardware,
    operation: str,
    bits: int = 1,
    changed_bits: int | None = None,
) -> Tuple[Hardware, Dict[str, Any]]:
    """Apply one operation, heating the hardware by the exact heat risen."""
    cost = operation_cost(hardware, operation, bits, changed_bits)
    rise = cost["heat"] / hardware.heat_capacity
    if cost["heat"] < 0:
        raise ValueError("operation heat must not be negative")
    next_hardware = replace(hardware,
                            temperature=hardware.temperature + rise)
    row = dict(cost)
    row["temperature_rise"] = rise
    row["temperature_after"] = next_hardware.temperature
    return next_hardware, row


def _sequence_item(item: Any, default_bits: int) -> Tuple[str, int, int | None]:
    if isinstance(item, str):
        return item, default_bits, None
    if isinstance(item, (tuple, list)):
        if len(item) == 2:
            return item[0], item[1], None
        if len(item) == 3:
            return item[0], item[1], item[2]
    raise ValueError(
        "each operation must be a name, (operation, bits), or "
        "(operation, bits, changed_bits)")


def run_operations(
    hardware: Hardware,
    operations: Iterable[Any],
    bits: int = 1,
) -> Dict[str, Any]:
    """Run a sequence of operations with temperature feedback.

    Each operation pays at the temperature left by the one before it, then
    its heat raises the temperature by ``heat / heat_capacity``.
    """
    if not isinstance(hardware, Hardware):
        raise TypeError("hardware must be a Hardware")
    if isinstance(bits, bool) or not isinstance(bits, int) or bits < 1:
        raise ValueError("bits must be a positive integer")
    rows: List[Dict[str, Any]] = []
    state = hardware
    total_heat = Fraction(0)
    total_landauer = Fraction(0)
    total_switch = Fraction(0)
    total_erased = 0
    for item in operations:
        name, item_bits, changed = _sequence_item(item, bits)
        state, row = apply_operation(state, name, item_bits, changed)
        rows.append(row)
        total_heat += row["heat"]
        total_landauer += row["landauer_heat"]
        total_switch += row["switch_heat"]
        total_erased += row["erased_bits"]
    max_temperature = max(
        [hardware.temperature] + [row["temperature_after"] for row in rows])
    return {
        "rows": rows,
        "operations": len(rows),
        "erased_bits": total_erased,
        "landauer_heat": total_landauer,
        "switch_heat": total_switch,
        "heat": total_heat,
        "initial_temperature": hardware.temperature,
        "final_temperature": state.temperature,
        "temperature_rise": state.temperature - hardware.temperature,
        "max_temperature": max_temperature,
    }


def cost_table(hardware: Hardware, bits: int = 1) -> Dict[str, Dict[str, Any]]:
    """Return one exact cost row for each of the five operations."""
    return {name: operation_cost(hardware, name, bits)
            for name in OPERATIONS}


def calibrate_switch_energy(
    measured_heat: Any,
    erased_bits_count: int,
    switch_units_count: int,
    temperature: Any,
    dynamic_per_kelvin: Any = Fraction(0),
    reference_temperature: Any = PhysicalCostLayer.ROOM_TEMP_T,
) -> Fraction:
    """Solve for the base switch energy from a measured operation heat.

    The Landauer floor at ``temperature`` is subtracted and the remainder is
    divided by the switch units times the dynamic factor at ``temperature``.
    A measurement below the floor is refused as a violated lower bound.
    """
    if (isinstance(erased_bits_count, bool)
            or not isinstance(erased_bits_count, int)
            or erased_bits_count < 0):
        raise ValueError("erased_bits_count must be a non-negative integer")
    if (isinstance(switch_units_count, bool)
            or not isinstance(switch_units_count, int)
            or switch_units_count < 1):
        raise ValueError("switch_units_count must be a positive integer")
    measured = _exact(measured_heat, "measured_heat")
    temperature_q = _exact(temperature, "temperature")
    dynamic = _exact(dynamic_per_kelvin, "dynamic_per_kelvin")
    reference = _exact(reference_temperature, "reference_temperature")
    if temperature_q <= 0:
        raise ValueError("temperature must be positive")
    if reference <= 0:
        raise ValueError("reference_temperature must be positive")
    if dynamic < 0:
        raise ValueError("dynamic_per_kelvin must not be negative")
    floor = erased_bits_count * landauer_per_bit(temperature_q)
    residual = measured - floor
    if residual < 0:
        raise ValueError(
            "measured heat is below the Landauer floor, so no physical "
            "switch energy is defined")
    factor = Fraction(1) + dynamic * (temperature_q - reference)
    if factor <= 0:
        raise ValueError(
            "the dynamic factor is not positive at this temperature")
    return residual / (switch_units_count * factor)


def calibrate_hardware(
    hardware: Hardware,
    measured_heat: Any,
    operation: str,
    bits: int = 1,
    changed_bits: int | None = None,
) -> Fraction:
    """Calibrate one base switch energy from one measured operation."""
    if not isinstance(hardware, Hardware):
        raise TypeError("hardware must be a Hardware")
    name = _op_name(operation)
    cost = operation_cost(hardware, name, bits, changed_bits)
    return calibrate_switch_energy(
        measured_heat,
        cost["erased_bits"],
        cost["switch_units"],
        hardware.temperature,
        hardware.dynamic_per_kelvin,
        hardware.reference_temperature,
    )


def calibrate_operation_switch_energy(
    operation: str,
    measured_heat: Any,
    bits: int = 1,
    changed_bits: int | None = None,
    temperature: Any = PhysicalCostLayer.ROOM_TEMP_T,
    dynamic_per_kelvin: Any = Fraction(0),
    reference_temperature: Any = PhysicalCostLayer.ROOM_TEMP_T,
) -> Fraction:
    """Solve one operation's base switch energy from its own measured heat."""
    name = _op_name(operation)
    erased = erased_bits(name, bits, changed_bits)
    units = switch_units(name, bits)
    return calibrate_switch_energy(
        measured_heat,
        erased,
        units,
        temperature,
        dynamic_per_kelvin,
        reference_temperature,
    )


def calibrate_hardware_operations(
    hardware: Hardware,
    measured_heats: Dict[str, Any],
    bits: int = 1,
) -> Hardware:
    """Return a copy of the hardware with one calibrated energy per operation.

    ``measured_heats`` maps each measured operation to its measured heat for
    ``bits`` bits.  An operation measured here gets its own base switch
    energy; every other operation keeps the shared ``switch_energy``.  An
    empty mapping is refused, and so is any measurement below the Landauer
    floor of its operation.
    """
    if not isinstance(hardware, Hardware):
        raise TypeError("hardware must be a Hardware")
    if not isinstance(measured_heats, dict) or not measured_heats:
        raise ValueError("at least one measured operation is needed")
    energies = dict(hardware.operation_switch_energies)
    for operation, measured in measured_heats.items():
        name = _op_name(operation)
        cost = operation_cost(hardware, name, bits, None)
        energies[name] = calibrate_switch_energy(
            measured,
            cost["erased_bits"],
            cost["switch_units"],
            hardware.temperature,
            hardware.dynamic_per_kelvin,
            hardware.reference_temperature,
        )
    return replace(hardware, operation_switch_energies=energies)
