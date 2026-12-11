#!/usr/bin/env python3
"""Run one RGB variant in a fresh process for clean wall/RSS measurement."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import tct_phase5_rgb_shell_topk_benchmark as benchmark
import tct_phase5_rgb_shell_topk_variants as variants

DEFAULT_SOURCE = Path('/home/ubuntu/upload/search_images/dpishaB8rzyn.jpg')
EXPECTED_DPISHA_HASH = '1beda5fa12ed11f689eb71e1bf0dae6cc5b779c242caf6c423be857186454f04'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=DEFAULT_SOURCE)
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--shell-budget', type=int, default=2)
    parser.add_argument('--shell-cache-capacity', type=int, default=16384)
    parser.add_argument('--variant', choices=['reference', variants.VARIANT_BOUNDED_SHELL_CACHE, variants.VARIANT_BOUNDED_SHELL_TUPLES], required=True)
    args = parser.parse_args()
    width, height, _raw, pixels = benchmark.load_sample(args.source, args.width)
    benchmark.CURRENT_SHELL_CACHE_CAPACITY = args.shell_cache_capacity
    run = benchmark.run_policy(width, height, pixels, args.shell_budget, args.variant)
    summary = {key: value for key, value in run.items() if key != 'records'}
    summary['source'] = str(args.source)
    summary['parameters'] = {'width': width, 'height': height, 'shell_budget': args.shell_budget, 'shell_cache_capacity': args.shell_cache_capacity}
    summary['record_hash_expected_for_dpisha'] = EXPECTED_DPISHA_HASH if 'dpisha' in str(args.source) else None
    summary['record_hash_matches_expected'] = summary['record_sha256'] == EXPECTED_DPISHA_HASH if 'dpisha' in str(args.source) else None
    print(json.dumps(summary, separators=(',', ':')))


if __name__ == '__main__':
    main()
