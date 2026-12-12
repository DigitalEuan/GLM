#!/usr/bin/env python3
"""Step 44: compact persisted relation-model representation.

Step 43 showed that the temporal-delta relation path is payload-useful but its
canonical JSON model is large.  This phase replaces only the persisted model
representation.  Candidate order is not recomputed or changed: the Step 42
model is used as the reference, and the compact loader must reproduce every
strict relation candidate list exactly.

The compact record contains a fixed binary header, declared perspective and
orientation identity, the training boundary, and sorted predecessor contexts.
Each context stores one 24-bit predecessor, a 16-bit candidate count, and
24-bit candidate addresses.  Global-frequency candidates are intentionally
omitted because this strict replay uses relation candidates only.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import importlib.util
import json
import resource
import struct
import time
from pathlib import Path

FORMAT = 'C3R5-STEP44-COMPACT-PERSISTED-MODEL-JSON'
MODEL_MAGIC = b'C3M44\x01'
MODEL_DIGEST_BYTES = 32
CHECKPOINT_DENOMINATOR = 8
REUSE_ANCHOR = 1
REUSE_HORIZON = 7
ADDRESS_LIMIT = 1 << 24


def load_step42(path: Path):
    spec = importlib.util.spec_from_file_location('step42_replay', path)
    if spec is None or spec.loader is None:
        raise ImportError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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


def address_bytes(address: int) -> bytes:
    if not 0 <= address < ADDRESS_LIMIT:
        raise ValueError('address outside 24-bit range')
    return address.to_bytes(3, 'big')


def compact_model(reference: dict[str, object]) -> bytes:
    perspective_code = 0 if reference['perspective'] == 'absolute_pcm16' else 1 if reference['perspective'] == 'temporal_delta_pcm16' else -1
    if perspective_code < 0 or reference['position_axis'] != 'time' or reference['orientation'] != 'forward_time':
        raise ValueError('unsupported perspective identity')
    relation = {int(previous): list(candidates) for previous, candidates in reference['relation_candidates'].items()}
    body = bytearray(struct.pack('>BBBBII', perspective_code, reference['channel'], 0, 0, reference['train_end'], len(relation)))
    for previous in sorted(relation):
        candidates = relation[previous]
        if len(candidates) > 256:
            raise ValueError('candidate list exceeds one-byte rank contract')
        body.extend(address_bytes(previous))
        body.extend(struct.pack('>H', len(candidates)))
        for candidate in candidates:
            body.extend(address_bytes(candidate))
    return MODEL_MAGIC + struct.pack('>I', len(body)) + bytes(body)


def load_compact(model_bytes: bytes, expected_hash: str, perspective: str, channel: int, train_end: int) -> dict[str, object]:
    if hashlib.sha256(model_bytes).hexdigest() != expected_hash:
        raise ValueError('compact model hash mismatch')
    header_len = len(MODEL_MAGIC) + 4
    if len(model_bytes) < header_len or not model_bytes.startswith(MODEL_MAGIC):
        raise ValueError('invalid compact model header')
    body_len = struct.unpack('>I', model_bytes[len(MODEL_MAGIC):header_len])[0]
    body = model_bytes[header_len:]
    if len(body) != body_len or len(body) < 12:
        raise ValueError('compact model length mismatch')
    perspective_code, model_channel, position_code, orientation_code, model_train_end, context_count = struct.unpack('>BBBBII', body[:12])
    expected_code = 0 if perspective == 'absolute_pcm16' else 1 if perspective == 'temporal_delta_pcm16' else -1
    if (perspective_code, model_channel, position_code, orientation_code, model_train_end) != (expected_code, channel, 0, 0, train_end):
        raise ValueError('compact model identity mismatch')
    offset = 12
    relation: dict[str, list[int]] = {}
    previous_addresses = set()
    for _ in range(context_count):
        if offset + 5 > len(body):
            raise ValueError('truncated compact context')
        previous = int.from_bytes(body[offset:offset + 3], 'big'); offset += 3
        count = struct.unpack('>H', body[offset:offset + 2])[0]; offset += 2
        if previous in previous_addresses:
            raise ValueError('duplicate compact predecessor')
        previous_addresses.add(previous)
        if offset + count * 3 > len(body):
            raise ValueError('truncated compact candidates')
        candidates = [int.from_bytes(body[offset + index:offset + index + 3], 'big') for index in range(0, count * 3, 3)]
        offset += count * 3
        if len(set(candidates)) != len(candidates):
            raise ValueError('duplicate compact candidate')
        relation[str(previous)] = candidates
    if offset != len(body):
        raise ValueError('compact model trailing bytes')
    return {'format': 'C3R5-MODEL-44-1', 'scope': 'strict_channel_local', 'channel': channel, 'perspective': perspective, 'position_axis': 'time', 'orientation': 'forward_time', 'train_end': train_end, 'candidate_limit': 256, 'relation_candidates': relation, 'global_candidates': []}


def wrap_payload(model_bytes: bytes, payload: bytes) -> bytes:
    return hashlib.sha256(model_bytes).digest() + payload


def decode_reused(step42, wrapped: bytes, model_bytes: bytes, model: dict[str, object], perspective: str, channel: int, prefix_samples: list[int]) -> tuple[list[int], dict[str, int]]:
    if len(wrapped) < MODEL_DIGEST_BYTES or wrapped[:MODEL_DIGEST_BYTES] != hashlib.sha256(model_bytes).digest():
        raise ValueError('compact model digest mismatch')
    payload = wrapped[MODEL_DIGEST_BYTES:]
    magic_len = len(step42.PAYLOAD_MAGIC)
    if len(payload) < magic_len + 4:
        raise ValueError('truncated payload')
    start = int.from_bytes(payload[magic_len:magic_len + 4], 'big')
    if start < model['train_end']:
        raise ValueError('payload precedes model training boundary')
    decode_model = dict(model)
    decode_model['train_end'] = start
    return step42.decode_payload(payload, decode_model, perspective, channel, prefix_samples)


def replay_view(step42, streams: list[list[int]], perspective: str) -> dict[str, object]:
    checkpoints = None
    rows = []
    for channel, samples in enumerate(streams):
        addresses = step42.perspective_encode(samples, perspective)
        checkpoints = step42.points(len(addresses))
        train_end = checkpoints[REUSE_ANCHOR]
        reference_bytes = step42.model_record(addresses, train_end, perspective, channel)
        reference_hash = hashlib.sha256(reference_bytes).hexdigest()
        reference = step42.load_model(reference_bytes, reference_hash, perspective, channel, train_end)
        compact_bytes = compact_model(reference)
        compact_hash = hashlib.sha256(compact_bytes).hexdigest()
        model = load_compact(compact_bytes, compact_hash, perspective, channel, train_end)
        assert model['relation_candidates'] == reference['relation_candidates']
        block_rows = []
        for block in range(REUSE_ANCHOR, min(CHECKPOINT_DENOMINATOR, REUSE_ANCHOR + REUSE_HORIZON)):
            start, end = checkpoints[block], checkpoints[block + 1]
            payload, encoded = step42.encode_payload(addresses, model, start, end, perspective, channel, samples)
            wrapped = wrap_payload(compact_bytes, payload)
            decoded_addresses, decoded = decode_reused(step42, wrapped, compact_bytes, model, perspective, channel, samples[:start])
            decoded_samples = step42.decode_block_samples(decoded_addresses, perspective, samples[start - 1])
            assert decoded_samples == samples[start:end]
            block_rows.append({'block': block, 'start': start, 'end': end, 'payload_sha256': hashlib.sha256(wrapped).hexdigest(), 'encoded': {**encoded, 'model_digest_bytes': MODEL_DIGEST_BYTES, 'wrapped_payload_bytes': len(wrapped), 'wrapped_payload_savings_vs_raw_addresses': encoded['raw_address_payload_bytes'] - len(wrapped)}, 'decoded': decoded, 'exact_roundtrip': decoded_samples == samples[start:end]})
        rejection_results = {}
        for label, bad in (
            ('truncated_model', lambda: load_compact(compact_bytes[:-1], compact_hash, perspective, channel, train_end)),
            ('wrong_model_hash', lambda: load_compact(compact_bytes, '0' * 64, perspective, channel, train_end)),
            ('wrong_perspective', lambda: load_compact(compact_bytes, compact_hash, 'temporal_delta_pcm16' if perspective == 'absolute_pcm16' else 'absolute_pcm16', channel, train_end)),
            ('wrong_payload_digest', lambda: decode_reused(step42, bytes([wrapped[0] ^ 1]) + wrapped[1:], compact_bytes, model, perspective, channel, samples[:checkpoints[REUSE_ANCHOR]])),
        ):
            try:
                bad(); rejection_results[label] = False
            except ValueError:
                rejection_results[label] = True
        assert all(rejection_results.values())
        rows.append({'channel': channel, 'train_end': train_end, 'reference_model_bytes': len(reference_bytes), 'reference_model_sha256': reference_hash, 'compact_model_bytes': len(compact_bytes), 'compact_model_sha256': compact_hash, 'model_candidate_lists_equal': model['relation_candidates'] == reference['relation_candidates'], 'blocks': block_rows, 'rejections_pass': rejection_results})
    aggregate = {
        'anchor_checkpoint': REUSE_ANCHOR,
        'reuse_horizon_blocks': REUSE_HORIZON,
        'transitions': sum(block['encoded']['transitions'] for row in rows for block in row['blocks']),
        'hits': sum(block['encoded']['hits'] for row in rows for block in row['blocks']),
        'misses': sum(block['encoded']['misses'] for row in rows for block in row['blocks']),
        'raw_address_payload_bytes': sum(block['encoded']['raw_address_payload_bytes'] for row in rows for block in row['blocks']),
        'reference_model_bytes_charged_once': sum(row['reference_model_bytes'] for row in rows),
        'compact_model_bytes_charged_once': sum(row['compact_model_bytes'] for row in rows),
        'payload_bytes_including_model_digest': sum(block['encoded']['wrapped_payload_bytes'] for row in rows for block in row['blocks']),
        'candidate_list_equality_pass': all(row['model_candidate_lists_equal'] for row in rows),
        'all_exact_roundtrips_pass': all(block['exact_roundtrip'] for row in rows for block in row['blocks']),
        'all_rejections_pass': all(all(row['rejections_pass'].values()) for row in rows),
    }
    aggregate['reference_total_persisted_bytes'] = aggregate['reference_model_bytes_charged_once'] + aggregate['payload_bytes_including_model_digest']
    aggregate['compact_total_persisted_bytes'] = aggregate['compact_model_bytes_charged_once'] + aggregate['payload_bytes_including_model_digest']
    aggregate['reference_total_savings_vs_raw'] = aggregate['raw_address_payload_bytes'] - aggregate['reference_total_persisted_bytes']
    aggregate['compact_total_savings_vs_raw'] = aggregate['raw_address_payload_bytes'] - aggregate['compact_total_persisted_bytes']
    aggregate['model_bytes_saved'] = aggregate['reference_model_bytes_charged_once'] - aggregate['compact_model_bytes_charged_once']
    aggregate['compact_model_reduction_percent'] = {'numerator': aggregate['model_bytes_saved'] * 100, 'denominator': aggregate['reference_model_bytes_charged_once']}
    aggregate['hit_rate'] = {'numerator': aggregate['hits'], 'denominator': aggregate['transitions']}
    return {'perspective': perspective, 'position_axis': 'time', 'orientation': 'forward_time', 'rows': rows, 'aggregate': aggregate}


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
    views = [replay_view(step42, streams, perspective) for perspective in ('absolute_pcm16', 'temporal_delta_pcm16')]
    result = {'format': FORMAT, 'method': {'real_sources_only': True, 'compact_record': 'binary header plus sorted predecessor contexts, 24-bit addresses, and 16-bit candidate counts', 'semantic_scope': 'strict relation candidates only; global-frequency table omitted because it is not used by this replay', 'model_identity': 'perspective, channel, time position axis, forward_time orientation, and training boundary', 'reuse_anchor': fraction(REUSE_ANCHOR, CHECKPOINT_DENOMINATOR), 'reuse_horizon_blocks': REUSE_HORIZON, 'payload_semantics': 'unchanged Step 40 bitmap-framed payload with compact-model SHA-256 digest binding', 'exact_arithmetic': arithmetic_audit, 'observational_float_note': 'elapsed_seconds is wall-clock instrumentation only'}, 'step42_dependency_sha256': hashlib.sha256(step42_path.read_bytes()).hexdigest(), 'audio': metadata, 'views': views, 'all_candidate_list_equality_pass': all(view['aggregate']['candidate_list_equality_pass'] for view in views), 'all_exact_roundtrips_pass': all(view['aggregate']['all_exact_roundtrips_pass'] for view in views), 'all_rejections_pass': all(view['aggregate']['all_rejections_pass'] for view in views), 'production_change': False, 'elapsed_seconds': time.perf_counter() - started, 'max_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    result['all_checks_pass'] = result['all_candidate_list_equality_pass'] and result['all_exact_roundtrips_pass'] and result['all_rejections_pass'] and arithmetic_audit['audit_pass'] and result['production_change'] is False
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': result['all_checks_pass'], 'candidate_equality': result['all_candidate_list_equality_pass'], 'exact_roundtrips': result['all_exact_roundtrips_pass'], 'rejections': result['all_rejections_pass'], 'elapsed_seconds': result['elapsed_seconds'], 'max_rss_kib': result['max_rss_kib']}, indent=2))


def fraction(numerator: int, denominator: int) -> dict[str, int]:
    return {'numerator': numerator, 'denominator': denominator}


if __name__ == '__main__':
    main()
