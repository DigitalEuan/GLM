#!/usr/bin/env python3
"""Step 39: conservative model-use gate over Step 38 accounting artifacts.

This is an analysis-only gate. It accepts only strict stream-local frozen-reuse
rows whose total cost, including metadata, is below raw storage in both the
minimum-literal and explicit-escape views. Pooled rows remain diagnostics and
are never eligible for the conservative strict result.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

FORMAT = 'C3R5-STEP39-MODEL-USE-GATE-JSON'
REQUIRED_INPUT_FORMAT = 'C3R5-STEP38-MODEL-PERSISTENCE-REUSE-JSON'


def valid_row(row: dict[str, object]) -> tuple[bool, list[str]]:
    reasons = []
    if row.get('view') != 'frozen_reuse_to_end':
        reasons.append('not_frozen_reuse_to_end')
    if row.get('scope') != 'strict_stream_local':
        reasons.append('not_strict_stream_local')
    payload = row.get('payload', {})
    raw = payload.get('raw_address_payload_bytes', 0)
    if row.get('total_bytes_including_model_minimum_view', raw + 1) >= raw:
        reasons.append('minimum_literal_total_not_below_raw')
    if row.get('total_bytes_including_model_explicit_token_view', raw + 1) >= raw:
        reasons.append('explicit_token_total_not_below_raw')
    if row.get('model_bytes_charged_once', 0) <= 0:
        reasons.append('missing_positive_model_cost')
    if row.get('payload_transitions', 0) <= 0:
        reasons.append('missing_positive_payload_transitions')
    if row.get('reuse_units_declared', 0) <= 0:
        reasons.append('missing_positive_reuse_units')
    if row.get('model_bytes_per_reuse_unit', {}).get('denominator', 0) <= 0:
        reasons.append('missing_reuse_amortization')
    return not reasons, reasons


def row_summary(row: dict[str, object]) -> dict[str, object]:
    payload = row['payload']
    raw = payload['raw_address_payload_bytes']
    return {
        'checkpoint': row['checkpoint'],
        'reuse_end': row['reuse_end'],
        'method': row['method'],
        'model_bytes_charged_once': row['model_bytes_charged_once'],
        'model_bytes_per_transition': row['model_bytes_per_transition'],
        'model_bytes_per_reuse_unit': row['model_bytes_per_reuse_unit'],
        'payload_minimum_bytes': payload['encoded_payload_bytes_minimum_view'],
        'payload_explicit_token_bytes': payload['encoded_payload_bytes_explicit_token_view'],
        'raw_payload_bytes': raw,
        'total_minimum_bytes': row['total_bytes_including_model_minimum_view'],
        'total_explicit_token_bytes': row['total_bytes_including_model_explicit_token_view'],
        'minimum_saving_bytes': raw - row['total_bytes_including_model_minimum_view'],
        'explicit_token_saving_bytes': raw - row['total_bytes_including_model_explicit_token_view'],
        'reuse_units_declared': row['reuse_units_declared'],
    }


def inspect(input_path: Path) -> dict[str, object]:
    source = json.loads(input_path.read_text())
    if source.get('format') != REQUIRED_INPUT_FORMAT:
        raise ValueError('unexpected Step 38 artifact format')
    if not source.get('all_checks_pass') or not source.get('all_mapping_roundtrips_pass'):
        raise ValueError('Step 38 artifact did not pass its checks')
    domains = []
    totals = {'strict_rows_tested': 0, 'strict_rows_eligible': 0, 'pooled_rows_tested': 0, 'pooled_rows_positive_for_diagnostic': 0}
    for domain in source['domains']:
        strict_eligible = []
        strict_tested = 0
        pooled_positive = []
        pooled_tested = 0
        for row in domain['rows']:
            if row.get('view') != 'frozen_reuse_to_end':
                continue
            if 'model_bytes_per_reuse_unit' not in row:
                raise ValueError('Step 38 artifact lacks final model_bytes_per_reuse_unit schema')
            ok, _reasons = valid_row(row)
            if row.get('scope') == 'strict_stream_local':
                strict_tested += 1
                if ok:
                    strict_eligible.append(row_summary(row))
            elif row.get('scope') == 'pooled_domain_shared':
                pooled_tested += 1
                minimum_positive = row['total_bytes_including_model_minimum_view'] < row['payload']['raw_address_payload_bytes']
                explicit_positive = row['total_bytes_including_model_explicit_token_view'] < row['payload']['raw_address_payload_bytes']
                if minimum_positive and explicit_positive:
                    pooled_positive.append(row_summary(row))
        totals['strict_rows_tested'] += strict_tested
        totals['strict_rows_eligible'] += len(strict_eligible)
        totals['pooled_rows_tested'] += pooled_tested
        totals['pooled_rows_positive_for_diagnostic'] += len(pooled_positive)
        domains.append({'domain': domain['domain'], 'source': domain['source'], 'strict_frozen_rows_tested': strict_tested, 'strict_eligible_rows': strict_eligible, 'pooled_frozen_rows_tested': pooled_tested, 'pooled_positive_diagnostic_rows': pooled_positive, 'strict_gate_pass': bool(strict_eligible), 'pooled_diagnostic_only': True})
    return {'format': FORMAT, 'source_artifact': str(input_path), 'source_artifact_sha256': hashlib.sha256(input_path.read_bytes()).hexdigest(), 'gate': {'name': 'strict_frozen_reuse_net_savings', 'requires_view': 'frozen_reuse_to_end', 'requires_scope': 'strict_stream_local', 'requires_minimum_literal_total_below_raw': True, 'requires_explicit_token_total_below_raw': True, 'requires_positive_model_payload_and_reuse_denominators': True, 'pooled_results_are_diagnostic_only': True, 'production_promotion': False}, 'domains': domains, 'totals': totals, 'all_source_checks_pass': True, 'production_change': False}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = inspect(args.input.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'strict_eligible_rows': result['totals']['strict_rows_eligible'], 'pooled_positive_diagnostic_rows': result['totals']['pooled_rows_positive_for_diagnostic'], 'production_change': False}, indent=2))


if __name__ == '__main__':
    main()
