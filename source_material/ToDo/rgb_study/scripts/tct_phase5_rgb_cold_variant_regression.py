#!/usr/bin/env python3
"""Compare the RGB reference and promoted variants in separate processes."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

SCRIPT = Path(__file__).resolve()
SINGLE_RUN = SCRIPT.parents[1] / 'working' / 'tct_phase5_rgb_shell_single_run.py'
DEFAULT_OUTPUT = SCRIPT.parents[1] / 'working' / 'phase5_rgb_cold_variant_regression.json'
CAPACITY = 32768
PROMOTED = 'variant4_bounded_shell_cache_precomputed_tuples'


def run_variant(label: str, source: Path, variant: str, width: int, shell_budget: int) -> dict[str, object]:
    command = [
        sys.executable, str(SINGLE_RUN), '--source', str(source), '--width', str(width),
        '--shell-budget', str(shell_budget), '--shell-cache-capacity', str(CAPACITY), '--variant', variant,
    ]
    environment = dict(os.environ)
    environment['PYTHONPATH'] = str(SCRIPT.parent) + os.pathsep + environment.get('PYTHONPATH', '')
    completed = subprocess.run(command, env=environment, capture_output=True, text=True, timeout=900)
    if completed.returncode != 0:
        raise RuntimeError(f'{label}/{variant} failed: {completed.stderr[-2000:]}')
    lines = [line for line in completed.stdout.splitlines() if line.strip()]
    return json.loads(lines[-1])


def run_image(label: str, source: Path, width: int, shell_budget: int) -> dict[str, object]:
    reference = run_variant(label, source, 'reference', width, shell_budget)
    promoted = run_variant(label, source, PROMOTED, width, shell_budget)
    checks = {
        'record_hash_equal': reference['record_sha256'] == promoted['record_sha256'],
        'candidate_metrics_equal': reference['metrics'] == promoted['metrics'],
        'exact_roundtrip': promoted['metrics']['exact_roundtrip'] is True,
        'promoted_capacity': promoted['rgb_variant_stats']['shell_cache_capacity'] == CAPACITY,
        'tuple_cache_populated': promoted['rgb_variant_stats']['tuple_cache_entries'] > 0,
    }
    return {
        'label': label,
        'source': str(source),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'reference': {key: reference[key] for key in ('record_sha256', 'metrics', 'wall_seconds', 'peak_rss_kib', 'rgb_query_stats', 'rgb_variant_stats', 'shell_cache_entries', 'shell_cache_value_references')},
        'promoted': {key: promoted[key] for key in ('record_sha256', 'metrics', 'wall_seconds', 'peak_rss_kib', 'rgb_query_stats', 'rgb_variant_stats', 'shell_cache_entries', 'shell_cache_value_references')},
        'checks': checks,
        'all_checks_pass': all(checks.values()),
        'cold_speed_ratio_reference_over_promoted': reference['wall_seconds'] / promoted['wall_seconds'],
        'rss_delta_kib_promoted_minus_reference': promoted['peak_rss_kib'] - reference['peak_rss_kib'],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--image', action='append', required=True, metavar='LABEL=PATH')
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--shell-budget', type=int, default=2)
    parser.add_argument('--workers', type=int, default=5)
    parser.add_argument('--output', type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    images = []
    for item in args.image:
        label, separator, path = item.partition('=')
        if not separator or not label or not path:
            raise SystemExit(f'Invalid --image value: {item!r}; use LABEL=PATH')
        source = Path(path).expanduser().resolve()
        if not source.is_file():
            raise SystemExit(f'Missing image: {source}')
        images.append((label, source))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    results = []
    with ThreadPoolExecutor(max_workers=min(args.workers, len(images))) as pool:
        futures = {pool.submit(run_image, label, source, args.width, args.shell_budget): label for label, source in images}
        for future in as_completed(futures):
            results.append(future.result())
    results.sort(key=lambda result: result['label'])
    payload = {
        'format': 'C3R5-RGB-COLD-VARIANT-REGRESSION-JSON',
        'method': {
            'fresh_process_per_variant': True,
            'reference_variant': 'reference',
            'promoted_variant': PROMOTED,
            'shell_cache_capacity': CAPACITY,
            'width': args.width,
            'shell_budget': args.shell_budget,
        },
        'images': results,
        'all_checks_pass': all(result['all_checks_pass'] for result in results),
    }
    args.output.write_text(json.dumps(payload, indent=2) + '\n')
    print(json.dumps({
        'output': str(args.output),
        'all_checks_pass': payload['all_checks_pass'],
        'images': [
            {
                'label': result['label'],
                'cold_speed_ratio_reference_over_promoted': result['cold_speed_ratio_reference_over_promoted'],
                'reference_peak_rss_kib': result['reference']['peak_rss_kib'],
                'promoted_peak_rss_kib': result['promoted']['peak_rss_kib'],
                'all_checks_pass': result['all_checks_pass'],
            }
            for result in results
        ],
    }, indent=2))
    if not payload['all_checks_pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
