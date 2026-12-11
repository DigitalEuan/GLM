#!/usr/bin/env python3
"""Step 18 pilot: larger-width and image-class regression.

Each case runs the existing full-policy benchmark in a fresh subprocess. The
benchmark compares the reference RGB candidate stream with all tested shell
variants and records exact hashes, round-trip results, timing, RSS, and cache
telemetry. This wrapper preserves each case artifact and emits one aggregate
JSON result under working/.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

STUDY_ROOT = Path(__file__).resolve().parents[1]
BENCHMARK = STUDY_ROOT / "scripts" / "tct_phase5_rgb_shell_topk_benchmark.py"
WORKING = STUDY_ROOT / "working"
DEFAULT_CASES = [
    ("low_colour_structured", Path("/home/ubuntu/upload/search_images/wWDbfx99ZwVu.png")),
    ("medium_colour", Path("/home/ubuntu/upload/search_images/gdqoz3QC9pio.png")),
    ("photographic", Path("/home/ubuntu/upload/search_images/dpishaB8rzyn.jpg")),
]


def run_case(label: str, source: Path, width: int, capacity: int, shell_budget: int) -> dict[str, object]:
    output = WORKING / f"phase5_step18_{label}_w{width}_c{capacity}.json"
    command = [
        sys.executable,
        str(BENCHMARK),
        "--source", str(source),
        "--width", str(width),
        "--shell-budget", str(shell_budget),
        "--shell-cache-capacity", str(capacity),
        "--output", str(output),
    ]
    started = time.perf_counter()
    completed = subprocess.run(command, cwd=STUDY_ROOT, text=True, capture_output=True)
    elapsed = time.perf_counter() - started
    if completed.returncode != 0:
        raise RuntimeError(
            f"case failed: {label} width={width} capacity={capacity}\n"
            f"stdout={completed.stdout[-4000:]}\nstderr={completed.stderr[-4000:]}"
        )
    payload = json.loads(output.read_text())
    case = payload["cases"][0]
    case["pilot_label"] = label
    case["pilot_process_wall_seconds"] = elapsed
    case["pilot_artifact"] = str(output)
    case["pilot_capacity"] = capacity
    return case


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=WORKING / "phase5_step18_width_class_pilot.json")
    parser.add_argument("--shell-budget", type=int, default=2)
    parser.add_argument("--widths", nargs="+", type=int, default=[256, 384])
    parser.add_argument("--capacities", nargs="+", type=int, default=[16384, 32768])
    args = parser.parse_args()
    cases = []
    for label, source in DEFAULT_CASES:
        for width in args.widths:
            for capacity in args.capacities:
                cases.append(run_case(label, source, width, capacity, args.shell_budget))
    result = {
        "format": "C3R5-STEP18-WIDTH-CLASS-PILOT-JSON",
        "method": {
            "real_sources_only": True,
            "fresh_process_per_case": True,
            "benchmark": str(BENCHMARK),
            "widths": args.widths,
            "capacities": args.capacities,
            "shell_budget": args.shell_budget,
            "variants_compared": "reference plus existing exact shell-cache variants",
        },
        "cases": cases,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "output": str(args.output),
        "cases": len(cases),
        "all_checks_pass": all(case["all_checks_pass"] for case in cases),
    }, indent=2))


if __name__ == "__main__":
    main()
