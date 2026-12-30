"""A read-only thermodynamic cost report for one PCGS example.

Created 30 December 2026 (Phase 508, temperature and computing cost).
Last altered 30 December 2026 (Phase 509): the ranking output separates the
model mapping effect from the calibration effect.  This
module uses ``reasoning.compute_thermo`` on the existing PCGS example that
``pcgs.physical_report`` also prices: the forward number-theoretic transform
over Z/17Z at length 4, whose declared ledger has 8 multiplications, 4
additions, 4 subtractions and 17 information bits.

The report has four parts, all exact :class:`fractions.Fraction` arithmetic:

* an operation cost table for Read, Write, Erase, XOR and Refuse, at the
  starting hardware state;
* the same table after a declared calibration measurement, solved with
  ``compute_thermo.calibrate_hardware``;
* the temperature trajectory of the NTT forward ledger under the calibrated
  dynamic hardware;
* a ranking of the PCGS costed examples by energy that separates two
  effects: the model mapping effect (PCGS physical layer against the computed
  thermo baseline, at the same base switch energy) and the calibration effect
  (thermo baseline against the computed thermo calibrated costs).

The calibration measurement (10 fJ to erase 8 bits at 300 K), the heat
capacity (1 mJ/K) and the linear dynamic coefficient (0.001 per K) are stated
model inputs, not measurements of a named machine.  The report writes nothing.

Run it with::

    PYTHONPATH=src python3 -m glm_universal.reasoning.compute_thermo_report
"""

from __future__ import annotations

import json
from fractions import Fraction
from typing import Any, Dict, List, Sequence, Tuple

from . import compute_thermo as ct
from . import pcgs
from .pcgs import PhysicalCostLayer

# Stated model inputs for this report, not measurements of a named machine.
START_TEMPERATURE_K = Fraction(300)
HEAT_CAPACITY_J_PER_K = Fraction(1, 1000)
DYNAMIC_PER_KELVIN = Fraction(1, 1000)
CALIBRATION_OPERATION = ct.ERASE
CALIBRATION_BITS = 8
CALIBRATION_MEASURED_HEAT_J = Fraction(1, 10**14)


def _hardware(switch_energy: Fraction) -> ct.Hardware:
    return ct.Hardware(
        temperature=START_TEMPERATURE_K,
        heat_capacity=HEAT_CAPACITY_J_PER_K,
        switch_energy=switch_energy,
        dynamic_per_kelvin=DYNAMIC_PER_KELVIN,
        reference_temperature=START_TEMPERATURE_K,
    )


def baseline_hardware() -> ct.Hardware:
    """The PCGS CMOS switching energy on declared dynamic hardware."""
    return _hardware(PhysicalCostLayer.cmos_per_op())


def calibrated_switch_energy(
    measured_heat: Fraction = CALIBRATION_MEASURED_HEAT_J,
) -> Fraction:
    """Calibrate base switch energy from the stated erase measurement."""
    return ct.calibrate_hardware(
        baseline_hardware(),
        measured_heat,
        CALIBRATION_OPERATION,
        bits=CALIBRATION_BITS,
    )


def calibrated_hardware() -> ct.Hardware:
    """The declared hardware after calibrating its base switch energy."""
    return _hardware(calibrated_switch_energy())


def _pcgs_example() -> Dict[str, Any]:
    ntt = pcgs.NumberTheoreticTransform(17, 4)
    transform = pcgs.transform_report(17, 4)
    return {
        "name": "NTT(17,4) forward",
        "prime": ntt.p,
        "length": ntt.n,
        "primitive_root": ntt.g,
        "ledger": ntt.declared_forward_cost().as_dict(),
        "measured_ledger": transform["measured_forward"],
        "cost_agrees": bool(transform["forward_cost_agrees"]),
    }


def pcgs_schedule(ledger: Dict[str, int]) -> List[Tuple[str, int]]:
    """Map one PCGS Cost ledger to operations in the thermo model.

    Every non-XOR algebraic operation is a one-bit Write (it overwrites one
    bit and pays one switch unit).  Every XOR is a one-bit reversible XOR
    (one switch unit, no erased bit).  Information bits beyond the bits
    already erased by those Writes are charged by one Erase operation; if the
    Writes already erase at least that many bits, no extra Erase is added.
    """
    writes = (
        ledger.get("mul", 0)
        + ledger.get("add", 0)
        + ledger.get("sub", 0)
        + ledger.get("modinv", 0)
        + ledger.get("cmp", 0)
    )
    xors = ledger.get("xor", 0)
    info_bits = ledger.get("info_bits", 0)
    extra_erase = max(0, info_bits - writes)
    schedule: List[Tuple[str, int]] = (
        [(ct.WRITE, 1)] * writes
        + [(ct.XOR, 1)] * xors
    )
    if extra_erase:
        schedule.append((ct.ERASE, extra_erase))
    return schedule


def _schedule_summary(schedule: Sequence[Tuple[str, int]]) -> List[Dict[str, Any]]:
    counts: Dict[str, Dict[str, int]] = {}
    for name, bits in schedule:
        row = counts.setdefault(name, {"operations": 0, "bits": 0})
        row["operations"] += 1
        row["bits"] += bits
    return [
        {"operation": name, "operations": row["operations"], "bits": row["bits"]}
        for name, row in sorted(counts.items())
    ]


def _operation_table(hardware: ct.Hardware) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    for name in ct.OPERATIONS:
        cost = ct.operation_cost(hardware, name, bits=1)
        rise = cost["heat"] / hardware.heat_capacity
        rows.append({
            "operation": name,
            "bits": 1,
            "erased_bits": cost["erased_bits"],
            "switch_units": cost["switch_units"],
            "landauer_heat_J": str(cost["landauer_heat"]),
            "switch_heat_J": str(cost["switch_heat"]),
            "heat_J": str(cost["heat"]),
            "temperature_before_K": str(hardware.temperature),
            "temperature_rise_K": str(rise),
            "temperature_after_K": str(hardware.temperature + rise),
        })
    return rows


def _trajectory(hardware: ct.Hardware,
                schedule: Sequence[Tuple[str, int]]) -> Dict[str, Any]:
    run = ct.run_operations(hardware, schedule)
    rows: List[Dict[str, Any]] = []
    for step, row in enumerate(run["rows"], start=1):
        rows.append({
            "step": step,
            "operation": row["operation"],
            "bits": row["bits"],
            "erased_bits": row["erased_bits"],
            "switch_units": row["switch_units"],
            "landauer_heat_J": str(row["landauer_heat"]),
            "switch_heat_J": str(row["switch_heat"]),
            "heat_J": str(row["heat"]),
            "temperature_before_K": str(row["temperature"]),
            "temperature_rise_K": str(row["temperature_rise"]),
            "temperature_after_K": str(row["temperature_after"]),
        })
    return {
        "operations": run["operations"],
        "erased_bits": run["erased_bits"],
        "landauer_heat_J": str(run["landauer_heat"]),
        "switch_heat_J": str(run["switch_heat"]),
        "heat_J": str(run["heat"]),
        "initial_temperature_K": str(run["initial_temperature"]),
        "final_temperature_K": str(run["final_temperature"]),
        "temperature_rise_K": str(run["temperature_rise"]),
        "max_temperature_K": str(run["max_temperature"]),
        "rows": rows,
    }


def _ranking() -> Dict[str, Any]:
    layer = PhysicalCostLayer
    ntt = pcgs.NumberTheoreticTransform(17, 4)
    rm = pcgs.ReedMullerCode(4)
    stencil = pcgs.SparseStencilOperator((-1, 2, -1), 8, "1-D Laplacian")
    _, stencil_cost = stencil.apply_with_cost([Fraction(1)] * 8)
    candidates = [
        ("RM(1,4) encode", rm.encode_with_cost((1 << 5) - 1)[1].as_dict()),
        ("NTT(17,4) forward", ntt.declared_forward_cost().as_dict()),
        ("NTT(17,4) inverse", ntt.declared_inverse_cost().as_dict()),
        ("sparse stencil n=8", stencil_cost.as_dict()),
    ]
    baseline = baseline_hardware()
    calibrated = calibrated_hardware()
    rows: List[Dict[str, Any]] = []
    for name, ledger in candidates:
        schedule = pcgs_schedule(ledger)
        pcgs_energy = (
            layer.cmos_energy(ledger["algebraic_total"])
            + layer.landauer_energy(ledger["info_bits"])
        )
        thermo_baseline = ct.run_operations(baseline, schedule)["heat"]
        thermo_calibrated = ct.run_operations(calibrated, schedule)["heat"]
        rows.append({
            "example": name,
            "pcgs_physical_J": pcgs_energy,
            "thermo_baseline_J": thermo_baseline,
            "thermo_calibrated_J": thermo_calibrated,
            "schedule": _schedule_summary(schedule),
        })
    pcgs_order = [
        row["example"] for row in
        sorted(rows, key=lambda row: (row["pcgs_physical_J"], row["example"]))
    ]
    baseline_order = [
        row["example"] for row in
        sorted(rows, key=lambda row: (row["thermo_baseline_J"], row["example"]))
    ]
    calibrated_order = [
        row["example"] for row in
        sorted(rows, key=lambda row: (row["thermo_calibrated_J"], row["example"]))
    ]
    out_rows = []
    for row in rows:
        out_rows.append({
            "example": row["example"],
            "pcgs_physical_J": str(row["pcgs_physical_J"]),
            "thermo_baseline_J": str(row["thermo_baseline_J"]),
            "thermo_calibrated_J": str(row["thermo_calibrated_J"]),
            "schedule": row["schedule"],
        })
    return {
        "pcgs_physical_ranking": pcgs_order,
        "thermo_baseline_ranking": baseline_order,
        "thermo_calibrated_ranking": calibrated_order,
        "model_mapping_changes_pcgs_ranking": pcgs_order != baseline_order,
        "calibration_changes_thermo_ranking": baseline_order != calibrated_order,
        "rows": out_rows,
        "note": (
            "ranking is ascending total energy. Two effects are reported "
            "apart. The model mapping effect compares the PCGS physical "
            "ranking with the thermo baseline ranking at the same base "
            "switch energy. It comes from the schedule mapping: each non-XOR "
            "algebraic operation becomes a one-bit Write with a switch cost "
            "and an erased bit, each XOR becomes a one-bit XOR, and "
            "information bits beyond those writes become one Erase operation "
            "that pays a switch cost for every erased bit. PCGS instead "
            "prices switching on algebraic_total and the Landauer floor on "
            "info_bits, with no switching cost for erasure. The calibration "
            "effect compares the thermo baseline ranking with the thermo "
            "calibrated ranking; calibration rescales every switch cost by "
            "one factor, so it changes the table magnitudes but does not "
            "change the thermo ranking. In this report the mapping swaps "
            "RM(1,4) encode and NTT(17,4) forward, and calibration leaves "
            "the thermo ranking unchanged."
        ),
    }


def report(
    measured_heat: Fraction = CALIBRATION_MEASURED_HEAT_J,
) -> Dict[str, Any]:
    """Return the read-only report as plain JSON-ready values."""
    example = _pcgs_example()
    baseline = baseline_hardware()
    switch = calibrated_switch_energy(measured_heat)
    calibrated = _hardware(switch)
    calibration = {
        "operation": CALIBRATION_OPERATION,
        "bits": CALIBRATION_BITS,
        "measured_heat_J": str(measured_heat),
        "temperature_K": str(START_TEMPERATURE_K),
        "heat_capacity_J_per_K": str(HEAT_CAPACITY_J_PER_K),
        "dynamic_per_kelvin": str(DYNAMIC_PER_KELVIN),
        "baseline_switch_energy_J": str(PhysicalCostLayer.cmos_per_op()),
        "calibrated_switch_energy_J": str(switch),
        "baseline_landauer_per_bit_J": str(ct.landauer_per_bit()),
        "note": (
            "the measured heat, heat capacity and dynamic coefficient are "
            "stated model inputs for this report, not a measurement of a "
            "named machine"
        ),
    }
    schedule = pcgs_schedule(example["ledger"])
    return {
        "read_only": True,
        "example": example,
        "calibration": calibration,
        "operation_costs": {
            "baseline": _operation_table(baseline),
            "calibrated": _operation_table(calibrated),
        },
        "temperature_trajectory": _trajectory(calibrated, schedule),
        "ranking": _ranking(),
    }


def main() -> None:
    print(json.dumps(report(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
