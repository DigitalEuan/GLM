#!/usr/bin/env python3
"""Fresh-process capacity sweep and bounded-cache tuple integration test."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import tct_phase5_rgb_shell_topk_variants as variants

DEFAULT_SOURCE = Path('/home/ubuntu/upload/search_images/dpishaB8rzyn.jpg')


def run_child(script: Path, source: Path, width: int, shell_budget: int, capacity: int, variant: str) -> dict[str, object]:
    command = [
        sys.executable, str(script), '--source', str(source), '--width', str(width),
        '--shell-budget', str(shell_budget), '--shell-cache-capacity', str(capacity), '--variant', variant,
    ]
    output = subprocess.check_output(command, text=True)
    return json.loads(output.strip().splitlines()[-1])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=DEFAULT_SOURCE)
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--shell-budget', type=int, default=2)
    parser.add_argument('--capacities', nargs='+', type=int, default=[8192, 16384, 32768])
    parser.add_argument('--output', type=Path, default=Path('/home/ubuntu/tct_color_codec/phase5_rgb_shell_capacity_sweep.json'))
    args = parser.parse_args()
    script = Path('/home/ubuntu/tct_phase5_rgb_shell_single_run.py')
    reference = run_child(script, args.source, args.width, args.shell_budget, 0, 'reference')
    bounded = []
    for capacity in args.capacities:
        print(f'RUN bounded capacity={capacity}', flush=True)
        bounded.append(run_child(script, args.source, args.width, args.shell_budget, capacity, variants.VARIANT_BOUNDED_SHELL_CACHE))
    winner = min(bounded, key=lambda row: float(row['wall_seconds']))
    print(f"WINNER capacity={winner['parameters']['shell_cache_capacity']}", flush=True)
    integrated = run_child(script, args.source, args.width, args.shell_budget, int(winner['parameters']['shell_cache_capacity']), variants.VARIANT_BOUNDED_SHELL_TUPLES)
    payload = {
        'format': 'C3R5-RGB-SHELL-CAPACITY-SWEEP-JSON',
        'source': str(args.source),
        'parameters': {'width': args.width, 'shell_budget': args.shell_budget, 'capacities': args.capacities},
        'reference': reference,
        'bounded_runs': bounded,
        'winner_rule': 'lowest fresh-process wall_seconds among tested bounded capacities',
        'winner': winner,
        'integrated_precomputed_tuple_run': integrated,
        'all_hashes_match_reference': all(row['record_sha256'] == reference['record_sha256'] for row in bounded + [integrated]),
        'all_roundtrips_exact': all(row['metrics']['exact_roundtrip'] is True for row in bounded + [integrated]),
    }
    args.output.write_text(json.dumps(payload, indent=2) + '\n')
    print(json.dumps({
        'output': str(args.output),
        'winner_capacity': winner['parameters']['shell_cache_capacity'],
        'all_hashes_match_reference': payload['all_hashes_match_reference'],
        'all_roundtrips_exact': payload['all_roundtrips_exact'],
    }, indent=2))
    if not payload['all_hashes_match_reference'] or not payload['all_roundtrips_exact']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
