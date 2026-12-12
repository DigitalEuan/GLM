#!/usr/bin/env python3
"""Run the promoted RGB working-space function against real images."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name('tct_phase5_deployment_pipeline.py')
DEFAULT_OUTPUT_DIR = SCRIPT.resolve().parents[1] / 'working'


def run_one(label: str, source: Path, output_dir: Path, width: int) -> dict[str, object]:
    output = output_dir / f'phase5_regression_{label}.json'
    command = [sys.executable, str(SCRIPT), '--source', str(source), '--width', str(width), '--output', str(output)]
    environment = dict(os.environ)
    environment['PYTHONPATH'] = str(SCRIPT.parent) + os.pathsep + environment.get('PYTHONPATH', '')
    completed = subprocess.run(command, env=environment, capture_output=True, text=True, timeout=900)
    if completed.returncode != 0:
        raise RuntimeError(f'{label} failed with exit {completed.returncode}: {completed.stderr[-2000:]}')
    result = json.loads(output.read_text())
    return {
        'label': label,
        'source': str(source),
        'source_sha256': result['source_sha256'],
        'sample': result['sample'],
        'all_checks_pass': result['all_checks_pass'],
        'checks': result['checks'],
        'record_sha256': result['record_sha256'],
        'relation_supported_states': result['relation_supported_states'],
        'relation_record_mismatch_count': result['relation_record_mismatch_count'],
        'metrics': {
            key: result['metrics'][key]
            for key in ('test_pixels', 'rank_records', 'literal_records', 'rank_coverage', 'literal_fraction', 'weighted_mean_rank', 'maximum_rank', 'exact_roundtrip')
        },
        'performance': result['performance'],
        'rgb_variant_stats': result['rgb_variant_stats'],
        'shell_cache_entries': result['shell_cache_entries'],
        'shell_cache_value_references': result['shell_cache_value_references'],
        'artifact': str(output),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--image', action='append', required=True, metavar='LABEL=PATH')
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--workers', type=int, default=5)
    parser.add_argument('--output', type=Path, default=DEFAULT_OUTPUT_DIR / 'phase5_rgb_multi_image_regression.json')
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
        futures = {pool.submit(run_one, label, source, args.output.parent, args.width): label for label, source in images}
        for future in as_completed(futures):
            results.append(future.result())
    results.sort(key=lambda result: result['label'])
    payload = {
        'format': 'C3R5-RGB-MULTI-IMAGE-REGRESSION-JSON',
        'method': {
            'deployment_script': str(SCRIPT),
            'width': args.width,
            'fresh_process_per_image': True,
            'reference_and_promoted_passes': 'same subprocess, reference first',
        },
        'images': results,
        'all_checks_pass': all(result['all_checks_pass'] for result in results),
        'all_relation_mismatches_zero': all(result['relation_record_mismatch_count'] == 0 for result in results),
    }
    args.output.write_text(json.dumps(payload, indent=2) + '\n')
    print(json.dumps({
        'output': str(args.output),
        'all_checks_pass': payload['all_checks_pass'],
        'images': [
            {
                'label': result['label'],
                'record_sha256': result['record_sha256'],
                'promoted_wall_seconds': result['performance']['promoted_wall_seconds'],
                'process_peak_rss_kib': result['performance']['process_peak_rss_kib'],
                'all_checks_pass': result['all_checks_pass'],
            }
            for result in results
        ],
    }, indent=2))
    if not payload['all_checks_pass'] or not payload['all_relation_mismatches_zero']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
