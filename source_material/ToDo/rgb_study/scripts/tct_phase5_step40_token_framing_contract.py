#!/usr/bin/env python3
"""Step 40: close the exact token-framing contract.

A one-byte rank alphabet has 256 values, so it cannot also reserve a distinct
escape byte while retaining all 256 ranks. This analysis therefore evaluates a
concrete bitmap-framed format: every transition has one miss bit; hit tokens
retain their one-byte rank; misses carry their three literal bytes. The bitmap
is charged exactly as ceil(transitions / 8). The legacy escape-token view is
retained only as a comparison and is explicitly marked abstract.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

FORMAT = 'C3R5-STEP40-TOKEN-FRAMING-CONTRACT-JSON'
REQUIRED_INPUT_FORMAT = 'C3R5-STEP38-MODEL-PERSISTENCE-REUSE-JSON'


def ceil_div(numerator: int, denominator: int) -> int:
    return (numerator + denominator - 1) // denominator


def analyze(input_path: Path) -> dict[str, object]:
    source = json.loads(input_path.read_text())
    if source.get('format') != REQUIRED_INPUT_FORMAT:
        raise ValueError('unexpected Step 38 artifact format')
    if not source.get('all_checks_pass') or not source.get('all_mapping_roundtrips_pass'):
        raise ValueError('Step 38 source checks did not pass')
    domains = []
    totals = {'strict_frozen_rows_tested': 0, 'strict_bitmap_eligible_rows': 0, 'pooled_bitmap_positive_diagnostic_rows': 0}
    for domain in source['domains']:
        strict_rows = []
        pooled_rows = []
        for row in domain['rows']:
            if row.get('view') != 'frozen_reuse_to_end':
                continue
            if 'model_bytes_per_reuse_unit' not in row:
                raise ValueError('Step 38 artifact lacks final amortization schema')
            payload = row['payload']
            transitions = payload['transitions']
            bitmap_bytes = ceil_div(transitions, 8)
            bitmap_payload = payload['rank_token_bytes'] + payload['literal_payload_bytes_minimum_view'] + bitmap_bytes
            bitmap_total = row['model_bytes_charged_once'] + bitmap_payload
            raw = payload['raw_address_payload_bytes']
            assert bitmap_bytes * 8 >= transitions
            assert bitmap_bytes * 8 < transitions + 8
            assert bitmap_payload == payload['rank_token_bytes'] + payload['literal_payload_bytes_minimum_view'] + ceil_div(transitions, 8)
            assert bitmap_total == row['model_bytes_charged_once'] + bitmap_payload
            entry = {
                'checkpoint': row['checkpoint'],
                'reuse_end': row['reuse_end'],
                'scope': row['scope'],
                'method': row['method'],
                'model_bytes_charged_once': row['model_bytes_charged_once'],
                'transitions': transitions,
                'misses': payload['misses'],
                'rank_token_bytes': payload['rank_token_bytes'],
                'literal_bytes': payload['literal_payload_bytes_minimum_view'],
                'bitmap_bytes': bitmap_bytes,
                'bitmap_framed_payload_bytes': bitmap_payload,
                'bitmap_framed_total_bytes': bitmap_total,
                'raw_payload_bytes': raw,
                'bitmap_framed_saving_bytes': raw - bitmap_total,
                'legacy_abstract_explicit_total_bytes': row['total_bytes_including_model_explicit_token_view'],
                'legacy_abstract_explicit_contract_is_wire_complete': False,
                'candidate_rank_alphabet_preserved': True,
            }
            if row['scope'] == 'strict_stream_local':
                strict_rows.append(entry)
            elif row['scope'] == 'pooled_domain_shared':
                pooled_rows.append(entry)
        eligible = [row for row in strict_rows if row['bitmap_framed_total_bytes'] < row['raw_payload_bytes']]
        pooled_positive = [row for row in pooled_rows if row['bitmap_framed_total_bytes'] < row['raw_payload_bytes']]
        totals['strict_frozen_rows_tested'] += len(strict_rows)
        totals['strict_bitmap_eligible_rows'] += len(eligible)
        totals['pooled_bitmap_positive_diagnostic_rows'] += len(pooled_positive)
        domains.append({'domain': domain['domain'], 'source': domain['source'], 'strict_frozen_rows_tested': len(strict_rows), 'strict_bitmap_eligible_rows': eligible, 'pooled_bitmap_positive_diagnostic_rows': pooled_positive, 'bitmap_framing': {'rank_values': 256, 'miss_bits_per_transition': 1, 'bitmap_bytes': 'ceil(transitions / 8)', 'miss_literal_bytes': 3, 'pooled_results_diagnostic_only': True}})
    return {'format': FORMAT, 'source_artifact': str(input_path), 'source_artifact_sha256': hashlib.sha256(input_path.read_bytes()).hexdigest(), 'contract': {'concrete_format': 'one miss bitmap bit per transition, one byte for each hit rank, three literal bytes for each miss', 'rank_alphabet': 'all 256 byte values retained', 'legacy_escape_view': 'abstract comparison only; no distinct escape byte can coexist with all 256 rank values in one byte', 'model_bytes_separate': True, 'production_promotion': False}, 'domains': domains, 'totals': totals, 'all_source_checks_pass': True, 'production_change': False}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = analyze(args.input.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'strict_bitmap_eligible_rows': result['totals']['strict_bitmap_eligible_rows'], 'pooled_bitmap_positive_diagnostic_rows': result['totals']['pooled_bitmap_positive_diagnostic_rows'], 'production_change': False}, indent=2))


if __name__ == '__main__':
    main()
