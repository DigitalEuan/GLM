#!/usr/bin/env python3
"""Step 43: exact persisted-model reuse horizons for PCM16 audio.

A model is frozen at an explicit rolling checkpoint and reused for one or more
later blocks without within-horizon updates.  The model is serialized once,
reloaded, and charged once per declared horizon.  Every block carries the raw
32-byte model digest before the Step 40 bitmap-framed payload, so a decoder can
verify that it is using the declared persisted model.

All data, address, rank, count, byte, and ratio calculations are integer-only.
The only floating-point value emitted is observational wall-clock duration;
RSS is an integer diagnostic.  A source AST audit rejects float literals,
float() calls, and true-division operators in both this script and Step 42.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import importlib.util
import json
import resource
import time
from pathlib import Path

FORMAT = 'C3R5-STEP43-MODEL-REUSE-HORIZONS-JSON'
MODEL_DIGEST_BYTES = 32
CHECKPOINT_DENOMINATOR = 8
HORIZONS = (1, 2, 4, 7)
ANCHORS = (1, 4)


def load_step42(path: Path):
    spec = importlib.util.spec_from_file_location('step42_replay', path)
    if spec is None or spec.loader is None:
        raise ImportError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fraction(numerator: int, denominator: int) -> dict[str, int]:
    return {'numerator': numerator, 'denominator': denominator}


def exact_arithmetic_audit(paths: list[Path]) -> dict[str, object]:
    findings = []
    for path in paths:
        tree = ast.parse(path.read_text(), filename=str(path))
        float_literals = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, float)]
        float_calls = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'float']
        true_divisions = [node.lineno for node in ast.walk(tree) if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)]
        findings.append({'path': str(path), 'float_literals': float_literals, 'float_calls': float_calls, 'true_divisions': true_divisions})
    assert all(not item['float_literals'] and not item['float_calls'] and not item['true_divisions'] for item in findings)
    return {'data_arithmetic': 'integer_only', 'float_sources_allowed': ['time.perf_counter() elapsed_seconds only'], 'audited_files': findings, 'audit_pass': True}


def wrap_payload(model_bytes: bytes, payload: bytes) -> bytes:
    return hashlib.sha256(model_bytes).digest() + payload


def decode_reused_payload(step42, wrapped: bytes, model_bytes: bytes, model: dict[str, object], perspective: str, channel: int, prefix_samples: list[int]) -> tuple[list[int], dict[str, int]]:
    if len(wrapped) < MODEL_DIGEST_BYTES:
        raise ValueError('missing persisted model digest')
    expected_digest = hashlib.sha256(model_bytes).digest()
    if wrapped[:MODEL_DIGEST_BYTES] != expected_digest:
        raise ValueError('persisted model digest mismatch')
    payload = wrapped[MODEL_DIGEST_BYTES:]
    magic_len = len(step42.PAYLOAD_MAGIC)
    if len(payload) < magic_len + 4:
        raise ValueError('truncated reused payload')
    start = int.from_bytes(payload[magic_len:magic_len + 4], 'big')
    if start < model['train_end']:
        raise ValueError('reuse payload precedes model training boundary')
    decode_model = dict(model)
    decode_model['train_end'] = start
    return step42.decode_payload(payload, decode_model, perspective, channel, prefix_samples)


def replay_horizon(step42, streams: list[list[int]], perspective: str, anchor: int, requested_horizon: int) -> dict[str, object] | None:
    block_end = min(CHECKPOINT_DENOMINATOR, anchor + requested_horizon)
    actual_horizon = block_end - anchor
    if actual_horizon <= 0:
        return None
    rows = []
    for channel, samples in enumerate(streams):
        addresses = step42.perspective_encode(samples, perspective)
        checkpoints = step42.points(len(addresses))
        train_end = checkpoints[anchor]
        model_bytes = step42.model_record(addresses, train_end, perspective, channel)
        model_digest = hashlib.sha256(model_bytes).hexdigest()
        model = step42.load_model(model_bytes, model_digest, perspective, channel, train_end)
        channel_payload = 0
        channel_raw = 0
        channel_hits = 0
        channel_misses = 0
        channel_blocks = []
        for block in range(anchor, block_end):
            start, end = checkpoints[block], checkpoints[block + 1]
            payload, encoded = step42.encode_payload(addresses, model, start, end, perspective, channel, samples)
            wrapped = wrap_payload(model_bytes, payload)
            decoded_addresses, decoded = decode_reused_payload(step42, wrapped, model_bytes, model, perspective, channel, samples[:start])
            decoded_samples = step42.decode_block_samples(decoded_addresses, perspective, samples[start - 1])
            assert decoded_samples == samples[start:end]
            assert decoded['transitions'] == encoded['transitions']
            assert decoded['hits'] == encoded['hits']
            channel_payload += len(wrapped)
            channel_raw += encoded['raw_address_payload_bytes']
            channel_hits += encoded['hits']
            channel_misses += encoded['misses']
            channel_blocks.append({'block': block, 'start': start, 'end': end, 'payload_sha256': hashlib.sha256(wrapped).hexdigest(), 'encoded': {**encoded, 'model_digest_bytes': MODEL_DIGEST_BYTES, 'wrapped_payload_bytes': len(wrapped), 'wrapped_payload_savings_vs_raw_addresses': encoded['raw_address_payload_bytes'] - len(wrapped)}, 'decoded': decoded, 'exact_roundtrip': decoded_samples == samples[start:end]})
        # Reuse is proven only if every block decodes with the same persisted hash.
        assert all(block['exact_roundtrip'] for block in channel_blocks)
        rows.append({'channel': channel, 'train_end': train_end, 'model_bytes': len(model_bytes), 'model_sha256': model_digest, 'reused_blocks': actual_horizon, 'blocks': channel_blocks, 'channel_payload_bytes': channel_payload, 'channel_raw_address_payload_bytes': channel_raw, 'channel_hits': channel_hits, 'channel_misses': channel_misses})
    aggregate = {
        'anchor_checkpoint': anchor,
        'requested_horizon_blocks': requested_horizon,
        'actual_horizon_blocks': actual_horizon,
        'transitions': sum(block['encoded']['transitions'] for row in rows for block in row['blocks']),
        'hits': sum(row['channel_hits'] for row in rows),
        'misses': sum(row['channel_misses'] for row in rows),
        'raw_address_payload_bytes': sum(row['channel_raw_address_payload_bytes'] for row in rows),
        'model_bytes_charged_once': sum(row['model_bytes'] for row in rows),
        'block_count': sum(len(row['blocks']) for row in rows),
        'model_digest_bytes_repeated': sum(len(row['blocks']) for row in rows) * MODEL_DIGEST_BYTES,
        'payload_bytes_excluding_model_digest': sum(block['encoded']['payload_bytes'] for row in rows for block in row['blocks']),
        'payload_bytes_including_model_digest': sum(row['channel_payload_bytes'] for row in rows),
    }
    assert aggregate['payload_bytes_including_model_digest'] == aggregate['payload_bytes_excluding_model_digest'] + aggregate['model_digest_bytes_repeated']
    aggregate['total_persisted_bytes'] = aggregate['model_bytes_charged_once'] + aggregate['payload_bytes_including_model_digest']
    aggregate['payload_only_savings_before_model_metadata'] = aggregate['raw_address_payload_bytes'] - aggregate['payload_bytes_including_model_digest']
    aggregate['payload_savings_excluding_repeated_model_digest'] = aggregate['raw_address_payload_bytes'] - aggregate['payload_bytes_excluding_model_digest']
    aggregate['total_savings_vs_raw_addresses'] = aggregate['raw_address_payload_bytes'] - aggregate['total_persisted_bytes']
    aggregate['hit_rate'] = fraction(aggregate['hits'], aggregate['transitions'])
    aggregate['literal_rate'] = fraction(aggregate['misses'], aggregate['transitions'])
    aggregate['model_bytes_per_transition'] = fraction(aggregate['model_bytes_charged_once'], aggregate['transitions'])
    aggregate['payload_bytes_per_transition'] = fraction(aggregate['total_persisted_bytes'], aggregate['transitions'])
    aggregate['all_exact_roundtrips_pass'] = all(block['exact_roundtrip'] for row in rows for block in row['blocks'])
    return {'perspective': perspective, 'anchor_checkpoint': fraction(anchor, CHECKPOINT_DENOMINATOR), 'requested_horizon_blocks': requested_horizon, 'actual_horizon_blocks': actual_horizon, 'position_axis': 'time', 'orientation': 'forward_time', 'rows': rows, 'aggregate': aggregate}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--audio', type=Path, required=True)
    parser.add_argument('--step42-script', type=Path, required=True)
    parser.add_argument('--max-audio-frames', type=int, default=300000)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    step42_path = args.step42_script.resolve()
    step42 = load_step42(step42_path)
    arithmetic_audit = exact_arithmetic_audit([Path(__file__).resolve(), step42_path])
    metadata, streams = step42.read_audio(args.audio.resolve(), args.max_audio_frames)
    views = []
    for perspective in ('absolute_pcm16', 'temporal_delta_pcm16'):
        for anchor in ANCHORS:
            for horizon in HORIZONS:
                view = replay_horizon(step42, streams, perspective, anchor, horizon)
                if view is not None:
                    views.append(view)
    result = {
        'format': FORMAT,
        'method': {'real_sources_only': True, 'model_scope': 'strict_channel_local', 'reuse_rule': 'model frozen at anchor prefix and charged once across actual horizon blocks; no within-horizon updates', 'horizon_units': 'rolling checkpoint blocks', 'payload_model_binding': 'raw 32-byte SHA-256 digest prepended to every block payload', 'position_axis': 'time', 'orientation': 'forward_time', 'exact_arithmetic': arithmetic_audit, 'observational_float_note': 'elapsed_seconds is wall-clock instrumentation only; no data, model, payload, ratio, or acceptance calculation uses floating point'},
        'step42_dependency_sha256': hashlib.sha256(step42_path.read_bytes()).hexdigest(),
        'audio': metadata,
        'views': views,
        'all_exact_roundtrips_pass': all(view['aggregate']['all_exact_roundtrips_pass'] for view in views),
        'production_change': False,
        'elapsed_seconds': time.perf_counter() - started,
        'max_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    }
    result['all_checks_pass'] = result['all_exact_roundtrips_pass'] and arithmetic_audit['audit_pass'] and result['production_change'] is False
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': result['all_checks_pass'], 'exact_roundtrips': result['all_exact_roundtrips_pass'], 'arithmetic_audit': arithmetic_audit['audit_pass'], 'elapsed_seconds': result['elapsed_seconds'], 'max_rss_kib': result['max_rss_kib']}, indent=2))


if __name__ == '__main__':
    main()
