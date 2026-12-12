#!/usr/bin/env python3
"""Inspect the exact Step 44 compact-model schema and block overhead.

The witness regenerates compact models from the real PCM16 source, parses every
binary field, checks the exact size equation, and combines the published full
artifact's seven-block payload rows into primitive byte categories.  It does
not use floating point.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import pathlib
import struct
from pathlib import Path


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def inspect_model(s44, s42, samples: list[int], perspective: str, channel: int) -> dict[str, object]:
    addresses = s42.perspective_encode(samples, perspective)
    train_end = s42.points(len(addresses))[1]
    reference_bytes = s42.model_record(addresses, train_end, perspective, channel)
    reference = s42.load_model(reference_bytes, hashlib.sha256(reference_bytes).hexdigest(), perspective, channel, train_end)
    compact = s44.compact_model(reference)
    body_length = int.from_bytes(compact[6:10], 'big')
    body = compact[10:]
    if body_length != len(body):
        raise AssertionError('body length mismatch')
    perspective_code, model_channel, position_code, orientation_code, model_train_end, context_count = struct.unpack('>BBBBII', body[:12])
    offset = 12
    candidate_address_count = 0
    contexts = []
    for _ in range(context_count):
        if offset + 5 > len(body):
            raise AssertionError('truncated context')
        predecessor = int.from_bytes(body[offset:offset + 3], 'big')
        offset += 3
        count = struct.unpack('>H', body[offset:offset + 2])[0]
        offset += 2
        offset += count * 3
        candidate_address_count += count
        contexts.append({'predecessor_address': predecessor, 'candidate_count': count, 'record_bytes': 5 + count * 3})
    size_check = offset == len(body) and len(compact) == 10 + 12 + context_count * 5 + candidate_address_count * 3
    if not size_check:
        raise AssertionError('compact size equation mismatch')
    return {'channel': channel, 'train_end': train_end, 'reference_model_bytes': len(reference_bytes), 'compact_model_bytes': len(compact), 'compact_model_sha256': hashlib.sha256(compact).hexdigest(), 'perspective_code': perspective_code, 'channel_code': model_channel, 'position_axis_code': position_code, 'orientation_code': orientation_code, 'context_count': context_count, 'candidate_address_count': candidate_address_count, 'outer_header_bytes': 10, 'body_fixed_bytes': 12, 'context_record_fixed_bytes': context_count * 5, 'candidate_address_bytes': candidate_address_count * 3, 'size_check': size_check, 'first_contexts': contexts[:3]}


def block_review(artifact_view: dict[str, object], block: int) -> dict[str, object]:
    channels = []
    for row in artifact_view['rows']:
        record = next(item for item in row['blocks'] if item['block'] == block)
        encoded = record['encoded']
        payload_header = encoded['payload_bytes'] - encoded['bitmap_bytes'] - encoded['token_bytes']
        if payload_header != 25:
            raise AssertionError('unexpected Step 42 fixed payload header')
        channels.append({'channel': row['channel'], 'start': record['start'], 'end': record['end'], 'transitions': encoded['transitions'], 'hits': encoded['hits'], 'misses': encoded['misses'], 'raw_address_bytes': encoded['raw_address_payload_bytes'], 'payload_header_bytes': payload_header, 'bitmap_bytes': encoded['bitmap_bytes'], 'rank_token_bytes': encoded['hits'], 'literal_token_bytes': encoded['misses'] * 3, 'token_bytes': encoded['token_bytes'], 'model_digest_bytes': 32, 'wrapped_payload_bytes': encoded['wrapped_payload_bytes']})
    keys = ('transitions', 'hits', 'misses', 'raw_address_bytes', 'payload_header_bytes', 'bitmap_bytes', 'rank_token_bytes', 'literal_token_bytes', 'token_bytes', 'model_digest_bytes', 'wrapped_payload_bytes')
    totals = {key: sum(channel[key] for channel in channels) for key in keys}
    return {'block': block, 'start': channels[0]['start'], 'end': channels[0]['end'], 'channels': channels, 'totals': totals}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--audio', type=Path, required=True)
    parser.add_argument('--step42-script', type=Path, required=True)
    parser.add_argument('--step44-script', type=Path, required=True)
    parser.add_argument('--artifact', type=Path, required=True)
    parser.add_argument('--max-audio-frames', type=int, default=300000)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    s42 = load(args.step42_script.resolve(), 'step42_review')
    s44 = load(args.step44_script.resolve(), 'step44_review')
    artifact = json.loads(args.artifact.read_text())
    metadata, streams = s42.read_audio(args.audio.resolve(), args.max_audio_frames)
    report = {'format': 'C3R5-STEP44-COMPACT-SCHEMA-OVERHEAD-REVIEW-JSON', 'source_sha256': metadata['source_sha256'], 'raw_pcm_sha256': metadata['raw_pcm_sha256'], 'step42_script_sha256': hashlib.sha256(args.step42_script.read_bytes()).hexdigest(), 'step44_script_sha256': hashlib.sha256(args.step44_script.read_bytes()).hexdigest(), 'step44_artifact_sha256': hashlib.sha256(args.artifact.read_bytes()).hexdigest(), 'schema': {'byte_order': 'big-endian', 'outer_header': [{'field': 'magic', 'bytes': 6, 'value_hex': s44.MODEL_MAGIC.hex()}, {'field': 'body_length', 'bytes': 4, 'encoding': 'unsigned integer'}], 'body_fixed': [{'field': 'perspective_code', 'bytes': 1}, {'field': 'channel', 'bytes': 1}, {'field': 'position_axis_code', 'bytes': 1, 'value': 0, 'meaning': 'time'}, {'field': 'orientation_code', 'bytes': 1, 'value': 0, 'meaning': 'forward_time'}, {'field': 'train_end', 'bytes': 4}, {'field': 'context_count', 'bytes': 4}], 'context_record': [{'field': 'predecessor_address', 'bytes': 3}, {'field': 'candidate_count', 'bytes': 2}, {'field': 'candidate_address', 'bytes': 3, 'repeated': 'candidate_count'}], 'size_equation': '10 + 12 + 5*context_count + 3*candidate_address_count', 'semantic_scope': 'strict relation candidate lists only; global-frequency table omitted'}, 'payload_schema': {'model_digest_prefix_bytes': 32, 'step42_fixed_payload_header_bytes': len(s42.PAYLOAD_MAGIC) + 4 + 4 + 4 + 3 + 2 + 1 + 1, 'bitmap_bytes': 'ceil(transitions/8)', 'hit_token_bytes': 1, 'miss_token_bytes': 3, 'wrapped_size_equation': '32 + 25 + ceil(transitions/8) + hits + 3*misses'}, 'models': [], 'blocks': []}
    for perspective in ('absolute_pcm16', 'temporal_delta_pcm16'):
        channels = [inspect_model(s44, s42, samples, perspective, channel) for channel, samples in enumerate(streams)]
        totals = {key: sum(channel[key] for channel in channels) for key in ('reference_model_bytes', 'compact_model_bytes', 'outer_header_bytes', 'body_fixed_bytes', 'context_record_fixed_bytes', 'candidate_address_bytes', 'context_count', 'candidate_address_count')}
        totals['model_bytes_saved'] = totals['reference_model_bytes'] - totals['compact_model_bytes']
        report['models'].append({'perspective': perspective, 'channels': channels, 'totals': totals})
        artifact_view = next(view for view in artifact['views'] if view['perspective'] == perspective)
        block_rows = [block_review(artifact_view, block) for block in range(1, 8)]
        keys = ('transitions', 'hits', 'misses', 'raw_address_bytes', 'payload_header_bytes', 'bitmap_bytes', 'rank_token_bytes', 'literal_token_bytes', 'token_bytes', 'model_digest_bytes', 'wrapped_payload_bytes')
        report['blocks'].append({'perspective': perspective, 'blocks': block_rows, 'seven_block_totals': {key: sum(row['totals'][key] for row in block_rows) for key in keys}})
    report['checks'] = {'artifact_all_checks_pass': artifact['all_checks_pass'], 'artifact_candidate_equality_pass': artifact['all_candidate_list_equality_pass'], 'artifact_exact_roundtrips_pass': artifact['all_exact_roundtrips_pass'], 'artifact_rejections_pass': artifact['all_rejections_pass'], 'all_schema_size_checks_pass': all(channel['size_check'] for model in report['models'] for channel in model['channels']), 'all_fixed_payload_header_checks_pass': all(channel['payload_header_bytes'] == 25 for view in report['blocks'] for block in view['blocks'] for channel in block['channels']), 'arithmetic_domain': 'all byte/count values are exact integers; no floating-point values used'}
    if not all(value for key, value in report['checks'].items() if isinstance(value, bool)):
        raise AssertionError('review checks failed')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'sha256': hashlib.sha256(args.output.read_bytes()).hexdigest(), 'checks': report['checks']}, indent=2))


if __name__ == '__main__':
    main()
