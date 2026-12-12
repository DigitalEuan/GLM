#!/usr/bin/env python3
"""Step 42: exact persisted-model audio replay.

This is a wire-level replay, not only a metric calculation.  A strict
channel-local model is frozen on a prefix, serialized canonically, hashed,
reloaded from bytes, and used by an encoder and decoder.  Payloads use the
Step 40 bitmap-framed contract: one miss bit per transition, one byte for a
zero-based hit rank, and three bytes for a literal address on a miss.

The original absolute PCM16 address view is the control.  The experimental
view uses the exact first sample followed by temporal sample deltas.  Both
views carry explicit position/orientation metadata.  The decoder refuses
perspective, stream, model-hash, truncation, and rank/address violations.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import resource
import struct
import time
import wave
from collections import Counter, defaultdict
from pathlib import Path

FORMAT = 'C3R5-STEP42-PERSISTED-AUDIO-REPLAY-JSON'
MODEL_MAGIC = b'C3M42\x01'
PAYLOAD_MAGIC = b'C3P42\x01'
CHECKPOINT_DENOMINATOR = 8
MAX_CANDIDATES = 256
ADDRESS_LIMIT = 1 << 24
ADDRESS_BYTES = 3
AUDIO_OFFSET = 65535
PCM_OFFSET = 32768


def fraction(n: int, d: int) -> dict[str, int]:
    return {'numerator': n, 'denominator': d}


def points(length: int) -> list[int]:
    return [(length * k) // CHECKPOINT_DENOMINATOR for k in range(CHECKPOINT_DENOMINATOR + 1)]


def ordered(counter: Counter[int]) -> list[int]:
    return [value for value, _count in sorted(counter.items(), key=lambda item: (-item[1], item[0]))[:MAX_CANDIDATES]]


def relation_for(addresses: list[int], end: int) -> dict[int, Counter[int]]:
    result: dict[int, Counter[int]] = defaultdict(Counter)
    for previous, current in zip(addresses[:end], addresses[1:end]):
        result[previous][current] += 1
    return result


def perspective_encode(samples: list[int], name: str) -> list[int]:
    if not samples:
        raise ValueError('empty stream')
    if name == 'absolute_pcm16':
        addresses = [sample + PCM_OFFSET for sample in samples]
    elif name == 'temporal_delta_pcm16':
        addresses = [samples[0] + PCM_OFFSET]
        addresses.extend((current - previous) + AUDIO_OFFSET for previous, current in zip(samples, samples[1:]))
    else:
        raise ValueError(f'unknown perspective: {name}')
    if any(not 0 <= address < ADDRESS_LIMIT for address in addresses):
        raise ValueError('perspective address outside 24-bit RGB space')
    return addresses


def perspective_decode(addresses: list[int], name: str) -> list[int]:
    if not addresses or any(not 0 <= address < ADDRESS_LIMIT for address in addresses):
        raise ValueError('invalid address stream')
    if name == 'absolute_pcm16':
        samples = [addresses[0] - PCM_OFFSET]
        samples.extend(address - PCM_OFFSET for address in addresses[1:])
    elif name == 'temporal_delta_pcm16':
        samples = [addresses[0] - PCM_OFFSET]
        samples.extend(samples[-1] + address - AUDIO_OFFSET for address in addresses[1:])
    else:
        raise ValueError(f'unknown perspective: {name}')
    if any(not -32768 <= sample <= 32767 for sample in samples):
        raise ValueError('decoded PCM16 sample outside range')
    return samples


def perspective_state(samples: list[int], start: int, name: str) -> int:
    if start <= 0:
        return 0
    if name == 'absolute_pcm16':
        return samples[start - 1] + PCM_OFFSET
    if name == 'temporal_delta_pcm16':
        return samples[start - 1]
    raise ValueError(name)


def decode_block_samples(addresses: list[int], name: str, previous_sample: int) -> list[int]:
    if name == 'absolute_pcm16':
        return [address - PCM_OFFSET for address in addresses]
    if name == 'temporal_delta_pcm16':
        samples = []
        current = previous_sample
        for address in addresses:
            current += address - AUDIO_OFFSET
            samples.append(current)
        return samples
    raise ValueError(name)


def canonical_json(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode('utf-8')


def model_record(addresses: list[int], train_end: int, perspective: str, channel: int, orientation: str = 'forward_time') -> bytes:
    relation = relation_for(addresses, train_end)
    relation_lists = {str(previous): ordered(targets) for previous, targets in sorted(relation.items())}
    global_list = ordered(Counter(addresses[:train_end]))
    record = {
        'format': 'C3R5-MODEL-42-1',
        'scope': 'strict_channel_local',
        'channel': channel,
        'perspective': perspective,
        'position_axis': 'time',
        'orientation': orientation,
        'train_end': train_end,
        'candidate_limit': MAX_CANDIDATES,
        'relation_candidates': relation_lists,
        'global_candidates': global_list,
    }
    return MODEL_MAGIC + struct.pack('>I', len(canonical_json(record))) + canonical_json(record)


def load_model(model_bytes: bytes, expected_hash: str, perspective: str, channel: int, train_end: int) -> dict[str, object]:
    if hashlib.sha256(model_bytes).hexdigest() != expected_hash:
        raise ValueError('model hash mismatch')
    if not model_bytes.startswith(MODEL_MAGIC) or len(model_bytes) < len(MODEL_MAGIC) + 4:
        raise ValueError('invalid model magic')
    length = struct.unpack('>I', model_bytes[len(MODEL_MAGIC):len(MODEL_MAGIC) + 4])[0]
    body = model_bytes[len(MODEL_MAGIC) + 4:]
    if len(body) != length:
        raise ValueError('model length mismatch')
    record = json.loads(body)
    if (record['perspective'], record['channel'], record['train_end'], record['position_axis'], record['orientation']) != (perspective, channel, train_end, 'time', 'forward_time'):
        raise ValueError('model perspective/channel/orientation mismatch')
    return record


def pack_address(address: int) -> bytes:
    if not 0 <= address < ADDRESS_LIMIT:
        raise ValueError('address outside 24-bit range')
    return address.to_bytes(ADDRESS_BYTES, 'big')


def encode_payload(addresses: list[int], model: dict[str, object], start: int, end: int, perspective: str, channel: int, samples: list[int]) -> tuple[bytes, dict[str, int]]:
    relation = {int(previous): targets for previous, targets in model['relation_candidates'].items()}
    bits: list[int] = []
    token_bytes = bytearray()
    hits = misses = rank_sum = 0
    for position in range(start, end):
        previous, actual = addresses[position - 1], addresses[position]
        candidates = relation.get(previous, [])
        try:
            rank = candidates.index(actual)
        except ValueError:
            bits.append(0)
            token_bytes.extend(pack_address(actual))
            misses += 1
        else:
            bits.append(1)
            token_bytes.append(rank)
            hits += 1
            rank_sum += rank + 1
    bitmap = bytearray((len(bits) + 7) // 8)
    for index, bit in enumerate(bits):
        if bit:
            bitmap[index // 8] |= 1 << (7 - (index % 8))
    state = perspective_state(samples, start, perspective)
    state_bytes = struct.pack('>H', state) if perspective == 'absolute_pcm16' else struct.pack('>h', state)
    header = PAYLOAD_MAGIC + struct.pack('>I', start) + struct.pack('>I', end) + struct.pack('>I', len(bits)) + pack_address(addresses[start - 1]) + state_bytes + struct.pack('>B', channel) + struct.pack('>B', 0 if perspective == 'absolute_pcm16' else 1)
    payload = bytes(header + bitmap + token_bytes)
    raw_bytes = len(bits) * ADDRESS_BYTES
    return payload, {'transitions': len(bits), 'hits': hits, 'misses': misses, 'rank_sum': rank_sum, 'raw_address_payload_bytes': raw_bytes, 'bitmap_bytes': len(bitmap), 'token_bytes': len(token_bytes), 'payload_bytes': len(payload), 'payload_savings_vs_raw_addresses': raw_bytes - len(payload)}


def decode_payload(payload: bytes, model: dict[str, object], expected_perspective: str, expected_channel: int, samples_prefix: list[int]) -> tuple[list[int], dict[str, int]]:
    fixed = len(PAYLOAD_MAGIC) + 4 + 4 + 4 + ADDRESS_BYTES + 2 + 1 + 1
    if len(payload) < fixed or not payload.startswith(PAYLOAD_MAGIC):
        raise ValueError('invalid payload magic or truncation')
    offset = len(PAYLOAD_MAGIC)
    start, end, transitions = struct.unpack('>III', payload[offset:offset + 12]); offset += 12
    previous_address = int.from_bytes(payload[offset:offset + 3], 'big'); offset += 3
    previous_state = struct.unpack('>H' if expected_perspective == 'absolute_pcm16' else '>h', payload[offset:offset + 2])[0]; offset += 2
    channel = payload[offset]; offset += 1
    perspective_code = payload[offset]; offset += 1
    perspective = 'absolute_pcm16' if perspective_code == 0 else 'temporal_delta_pcm16' if perspective_code == 1 else 'invalid'
    if perspective != expected_perspective or channel != expected_channel:
        raise ValueError('payload perspective/channel mismatch')
    if end < start or transitions != end - start or transitions == 0:
        raise ValueError('invalid payload range')
    if start != model['train_end']:
        raise ValueError('payload/model training boundary mismatch')
    bitmap_bytes = (transitions + 7) // 8
    if len(payload) < offset + bitmap_bytes:
        raise ValueError('truncated payload bitmap')
    bitmap = payload[offset:offset + bitmap_bytes]; offset += bitmap_bytes
    relation = {int(previous): targets for previous, targets in model['relation_candidates'].items()}
    addresses = []
    previous = previous_address
    rank_sum = hits = misses = 0
    for index in range(transitions):
        is_hit = (bitmap[index // 8] >> (7 - (index % 8))) & 1
        candidates = relation.get(previous, [])
        if is_hit:
            if offset >= len(payload):
                raise ValueError('truncated rank token')
            rank = payload[offset]; offset += 1
            if rank >= len(candidates):
                raise ValueError('rank outside persisted candidate list')
            actual = candidates[rank]
            hits += 1; rank_sum += rank + 1
        else:
            if offset + 3 > len(payload):
                raise ValueError('truncated literal token')
            actual = int.from_bytes(payload[offset:offset + 3], 'big'); offset += 3
            if actual >= ADDRESS_LIMIT:
                raise ValueError('literal address outside 24-bit range')
            misses += 1
        addresses.append(actual); previous = actual
    if offset != len(payload):
        raise ValueError('payload trailing bytes')
    if expected_perspective == 'absolute_pcm16':
        expected_state = samples_prefix[-1] + PCM_OFFSET if samples_prefix else 0
    else:
        expected_state = samples_prefix[-1] if samples_prefix else 0
    if previous_state != expected_state:
        raise ValueError('perspective predecessor state mismatch')
    return addresses, {'transitions': transitions, 'hits': hits, 'misses': misses, 'rank_sum': rank_sum, 'bitmap_bytes': bitmap_bytes, 'token_bytes': len(payload) - fixed - bitmap_bytes, 'payload_bytes': len(payload)}


def read_audio(path: Path, max_frames: int) -> tuple[dict[str, object], list[list[int]]]:
    with wave.open(str(path), 'rb') as wav:
        channels, width, rate, frames, compression = wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes(), wav.getcomptype()
        if width != 2 or compression != 'NONE':
            raise ValueError('expected uncompressed PCM16')
        used = min(frames, max_frames)
        raw = wav.readframes(used)
    interleaved = [int.from_bytes(raw[i:i + 2], 'little', signed=True) for i in range(0, len(raw), 2)]
    streams = [interleaved[channel::channels] for channel in range(channels)]
    return {'channels': channels, 'sample_rate': rate, 'frames_used': used, 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'raw_pcm_sha256': hashlib.sha256(raw).hexdigest()}, streams


def replay_view(streams: list[list[int]], perspective: str, checkpoint: int) -> dict[str, object]:
    rows = []
    for channel, samples in enumerate(streams):
        addresses = perspective_encode(samples, perspective)
        p = points(len(addresses)); train_end, end = p[checkpoint], p[checkpoint + 1]
        if train_end == 0 or end <= train_end:
            raise ValueError('checkpoint has insufficient prefix or test block')
        model_bytes = model_record(addresses, train_end, perspective, channel)
        model_hash = hashlib.sha256(model_bytes).hexdigest()
        model = load_model(model_bytes, model_hash, perspective, channel, train_end)
        payload, encoded = encode_payload(addresses, model, train_end, end, perspective, channel, samples)
        decoded_addresses, decoded = decode_payload(payload, model, perspective, channel, samples[:train_end])
        decoded_samples = decode_block_samples(decoded_addresses, perspective, samples[train_end - 1])
        expected_samples = samples[train_end:end]
        assert decoded_samples == expected_samples
        assert hashlib.sha256(model_bytes).hexdigest() == model_hash
        rejection_results = {}
        wrong_orientation = model_bytes.replace(b'"orientation":"forward_time"', b'"orientation":"reverse_time"')
        wrong_position = model_bytes.replace(b'"position_axis":"time"', b'"position_axis":"frequency"')
        for label, bad in (
            ('tampered_model_hash', lambda: load_model(model_bytes, '0' * 64, perspective, channel, train_end)),
            ('truncated_payload', lambda: decode_payload(payload[:-1], model, perspective, channel, samples[:train_end])),
            ('wrong_perspective', lambda: decode_payload(payload, model, 'temporal_delta_pcm16' if perspective == 'absolute_pcm16' else 'absolute_pcm16', channel, samples[:train_end])),
            ('wrong_orientation', lambda: load_model(wrong_orientation, hashlib.sha256(wrong_orientation).hexdigest(), perspective, channel, train_end)),
            ('wrong_position_axis', lambda: load_model(wrong_position, hashlib.sha256(wrong_position).hexdigest(), perspective, channel, train_end)),
        ):
            try:
                bad(); rejection_results[label] = False
            except ValueError:
                rejection_results[label] = True
        assert all(rejection_results.values())
        rows.append({'channel': channel, 'train_end': train_end, 'test_end': end, 'model_bytes': len(model_bytes), 'model_sha256': model_hash, 'payload_sha256': hashlib.sha256(payload).hexdigest(), 'encoded': encoded, 'decoded': decoded, 'rejections_pass': rejection_results, 'exact_roundtrip': decoded_samples == expected_samples, 'decoded_pcm_sha256': hashlib.sha256(b''.join(int(sample).to_bytes(2, 'little', signed=True) for sample in decoded_samples)).hexdigest()})
    aggregate = {key: sum(row['encoded'][key] for row in rows) for key in ('transitions', 'hits', 'misses', 'raw_address_payload_bytes', 'bitmap_bytes', 'token_bytes', 'payload_bytes', 'payload_savings_vs_raw_addresses')}
    aggregate['hit_rate'] = fraction(aggregate['hits'], aggregate['transitions'])
    aggregate['model_bytes'] = sum(row['model_bytes'] for row in rows)
    aggregate['total_persisted_bytes'] = aggregate['model_bytes'] + aggregate['payload_bytes']
    aggregate['total_savings_vs_raw_addresses'] = aggregate['raw_address_payload_bytes'] - aggregate['total_persisted_bytes']
    return {'perspective': perspective, 'checkpoint': fraction(checkpoint, CHECKPOINT_DENOMINATOR), 'position_axis': 'time', 'orientation': 'forward_time', 'rows': rows, 'aggregate': aggregate, 'all_exact_roundtrips_pass': all(row['exact_roundtrip'] for row in rows), 'all_rejection_tests_pass': all(row['rejections_pass'] and all(row['rejections_pass'].values()) for row in rows)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--audio', type=Path, required=True)
    parser.add_argument('--max-audio-frames', type=int, default=300000)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    metadata, streams = read_audio(args.audio.resolve(), args.max_audio_frames)
    all_views = []
    for checkpoint in range(1, CHECKPOINT_DENOMINATOR):
        all_views.extend(replay_view(streams, perspective, checkpoint) for perspective in ('absolute_pcm16', 'temporal_delta_pcm16'))
    result = {'format': FORMAT, 'method': {'real_sources_only': True, 'model_scope': 'strict_channel_local', 'model_serialization': 'canonical JSON body with binary magic and length prefix', 'payload_contract': 'miss bitmap, zero-based rank byte for hits, three-byte literal address for misses', 'position_axis': 'time', 'orientation': 'forward_time', 'perspective_replay': 'decode addresses then apply exact inverse to PCM16', 'rotation_policy': 'not silently applied; any future orientation/rotation must be an explicit invertible transform and part of the model/payload identity'}, 'audio': metadata, 'views': all_views, 'all_exact_roundtrips_pass': all(view['all_exact_roundtrips_pass'] for view in all_views), 'all_rejection_tests_pass': all(view['all_rejection_tests_pass'] for view in all_views), 'production_change': False, 'elapsed_seconds': time.perf_counter() - started, 'max_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    result['all_checks_pass'] = result['all_exact_roundtrips_pass'] and result['all_rejection_tests_pass'] and result['production_change'] is False
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': result['all_checks_pass'], 'exact_roundtrips': result['all_exact_roundtrips_pass'], 'rejections': result['all_rejection_tests_pass'], 'elapsed_seconds': result['elapsed_seconds'], 'max_rss_kib': result['max_rss_kib']}, indent=2))


if __name__ == '__main__':
    main()
