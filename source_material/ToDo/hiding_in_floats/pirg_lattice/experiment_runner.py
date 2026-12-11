"""Deterministic experiment runner for pirg_lattice.

Pilot commands from source_material/ToDo/hiding_in_floats:

    PYTHONPATH=. python -m pirg_lattice.experiment_runner \
        --experiment e5b --case all \
        --output pirg_lattice/results/generated

    PYTHONPATH=. python -m pirg_lattice.experiment_runner \
        --experiment e5b --replay pirg_lattice/results/generated

The runner never overwrites the recorded results directory unless the caller
explicitly points --output there. All arithmetic in the E5b model is exact.
"""
from argparse import ArgumentParser
from fractions import Fraction
import json
from pathlib import Path
import platform

BUDGET_EXPONENTS = (8, 10, 12, 14, 16, 18)
CASES = {
    "c1-4": {
        "model": "x<-x^2+1/4",
        "x0": Fraction(1, 5),
        "c": Fraction(1, 4),
        "filename": "E5b_quad_c1-4.json",
    },
    "a1-10": {
        "model": "x<-x^2+1/10",
        "x0": Fraction(1, 5),
        "c": Fraction(1, 10),
        "filename": "E5b_quad_a1-10.json",
    },
}


def bit_sizes(x):
    numerator_bits = abs(x.numerator).bit_length()
    denominator_bits = x.denominator.bit_length()
    return numerator_bits, denominator_bits, max(numerator_bits, denominator_bits)


def run_case(case_name):
    case = CASES[case_name]
    rows = []
    for exponent in BUDGET_EXPONENTS:
        budget = 2**exponent
        x = case["x0"]
        step = 0
        numerator_bits, denominator_bits, max_bits = bit_sizes(x)
        bits = max_bits
        while bits <= budget:
            x = x * x + case["c"]
            step += 1
            numerator_bits, denominator_bits, max_bits = bit_sizes(x)
            bits = max_bits
        row = {
            "log2_budget": exponent,
            "cap_step": step,
            "numerator_bits_at_cap": numerator_bits,
            "denominator_bits_at_cap": denominator_bits,
            "max_bits_at_cap": max_bits,
        }
        if case_name == "c1-4":
            row["survived_T40"] = step >= 40
        else:
            row["certified_window"] = step - 1
        rows.append(row)
    return {
        "schema_version": 1,
        "experiment": "E5b",
        "model": case["model"],
        "x0": f"{case['x0'].numerator}/{case['x0'].denominator}",
        "c": f"{case['c'].numerator}/{case['c'].denominator}",
        "arithmetic": "fractions.Fraction; no materialised floats",
        "budget_definition": "abort after the first update whose numerator or denominator bit length exceeds 2^log2_budget",
        "measurements": {
            "cost": "numerator_bits_at_cap, denominator_bits_at_cap, max_bits_at_cap, cap_step",
            "certification": "not measured by E5b; this experiment measures exact-state cost only",
        },
        "seed": 0,
        "runner": "pirg_lattice.experiment_runner",
        "python": platform.python_version(),
        "rows": rows,
    }


def check_case(data):
    if data.get("schema_version") != 1 or data.get("experiment") != "E5b":
        return False, "unsupported schema or experiment"
    rows = data.get("rows", [])
    if not rows:
        return False, "no rows"
    for row in rows:
        exponent = row["log2_budget"]
        if row["cap_step"] != exponent - 1:
            return False, f"cap-step law failed at exponent {exponent}"
        if row["max_bits_at_cap"] <= 2**exponent:
            return False, f"cap measurement is not over budget at exponent {exponent}"
    return True, f"{len(rows)} rows; cap-step law holds"


def write_case(case_name, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    data = run_case(case_name)
    ok, message = check_case(data)
    if not ok:
        raise RuntimeError(message)
    path = output_dir / CASES[case_name]["filename"]
    path.write_text(json.dumps(data, indent=2) + "\n")
    return path, message


def replay(path):
    paths = sorted(path.glob("E5b_quad_*.json")) if path.is_dir() else [path]
    if not paths:
        raise FileNotFoundError(f"no E5b files found under {path}")
    for item in paths:
        data = json.loads(item.read_text())
        ok, message = check_case(data)
        if not ok:
            raise RuntimeError(f"{item}: {message}")
        print(f"REPLAY PASS {item}: {message}")


def main():
    parser = ArgumentParser(description="Run or replay deterministic pirg_lattice experiments")
    parser.add_argument("--experiment", choices=["e5b"], default="e5b")
    parser.add_argument("--case", choices=["c1-4", "a1-10", "all"], default="all")
    parser.add_argument("--output", type=Path, default=Path("pirg_lattice/results/generated"))
    parser.add_argument("--replay", type=Path, help="replay one generated JSON file or a directory")
    args = parser.parse_args()
    if args.replay:
        replay(args.replay)
        return
    names = list(CASES) if args.case == "all" else [args.case]
    for name in names:
        path, message = write_case(name, args.output)
        print(f"GENERATED {path}: {message}")


if __name__ == "__main__":
    main()
