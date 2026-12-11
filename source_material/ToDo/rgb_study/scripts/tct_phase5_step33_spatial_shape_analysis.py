#!/usr/bin/env python3
"""Step 33: exact spatial/shape analysis over the domain-neutral stream contract.

This is descriptive analysis, not a predictor.  Each stream retains its own
boundary.  An address-feature index is compared with an exhaustive oracle for
deterministic observed and absent queries.  Image features use raster
neighbour geometry; audio and puzzle features use exact one-dimensional
predecessor/successor and native-integer deltas.
"""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
import wave
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image

FORMAT = 'C3R5-STEP33-SPATIAL-SHAPE-ANALYSIS-JSON'
QUERY_LIMIT = 128


def rgb_tuple(address: int) -> tuple[int, int, int]:
    return address >> 16, (address >> 8) & 255, address & 255


def rgb_sq(a: int, b: int) -> int:
    ar, ag, ab = rgb_tuple(a)
    br, bg, bb = rgb_tuple(b)
    return (ar - br) ** 2 + (ag - bg) ** 2 + (ab - bb) ** 2


def audio_address(sample: int) -> int:
    value = sample + 32768
    return (value >> 8) << 8 | (value & 255)


def audio_sample(address: int) -> int:
    return (((address >> 8) & 255) << 8 | (address & 255)) - 32768


def query_values(streams: list[dict[str, object]]) -> list[int]:
    observed = sorted({address for stream in streams for address in stream['addresses']})
    values = observed if len(observed) <= QUERY_LIMIT else [observed[(i * len(observed)) // QUERY_LIMIT] for i in range(QUERY_LIMIT)]
    absent = next((candidate for candidate in (0, 1, 0xFFFFFE, 0xFFFFFF) if candidate not in set(observed)), None)
    if absent is None:
        absent = next(candidate for candidate in range(1 << 24) if candidate not in set(observed))
    return values + [absent]


def site_feature(stream: dict[str, object], position: int) -> tuple:
    addresses = stream['addresses']
    natives = stream['native']
    address = addresses[position]
    previous = addresses[position - 1] if position else None
    following = addresses[position + 1] if position + 1 < len(addresses) else None
    native = natives[position]
    previous_native = natives[position - 1] if position else None
    following_native = natives[position + 1] if position + 1 < len(natives) else None
    native_delta_previous = abs(native - previous_native) if previous_native is not None else None
    native_delta_next = abs(following_native - native) if following_native is not None else None
    if stream['kind'] == 'image':
        x = position % stream['width']
        y = position // stream['width']
        neighbours = []
        for dx, dy, bit in ((-1, 0, 1), (1, 0, 2), (0, -1, 4), (0, 1, 8)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < stream['width'] and 0 <= ny < stream['height']:
                neighbours.append((bit, addresses[ny * stream['width'] + nx]))
        shape_mask = sum(bit for bit, _value in neighbours)
        geometry = tuple((bit, rgb_sq(address, value)) for bit, value in neighbours)
        shape = ('image_4neighbour', shape_mask, geometry)
        coordinate = (x, y)
    else:
        shape = ('line', int(previous is not None), int(following is not None), native_delta_previous, native_delta_next)
        coordinate = (position,)
    return (stream['id'], position, address, coordinate, previous, following, native, previous_native, following_native, native_delta_previous, native_delta_next, shape)


def exhaustive_features(streams: list[dict[str, object]], address: int) -> list[tuple]:
    return sorted(site_feature(stream, position) for stream in streams for position, value in enumerate(stream['addresses']) if value == address)


class FeatureIndex:
    def __init__(self, streams: list[dict[str, object]]):
        self.by_address: dict[int, list[tuple]] = defaultdict(list)
        self.shape_counts: Counter[tuple] = Counter()
        self.position_counts: Counter[int] = Counter()
        self.operation_counts = Counter()
        for stream in streams:
            for position, address in enumerate(stream['addresses']):
                feature = site_feature(stream, position)
                self.by_address[address].append(feature)
                self.shape_counts[feature[-1]] += 1
                self.position_counts[position] += 1
                self.operation_counts['site_features_built'] += 1
        for features in self.by_address.values():
            features.sort()

    def lookup(self, address: int) -> list[tuple]:
        self.operation_counts['address_feature_lookups'] += 1
        return list(self.by_address.get(address, []))


def validate(streams: list[dict[str, object]]) -> dict[str, object]:
    index = FeatureIndex(streams)
    queries = query_values(streams)
    mismatches = []
    for address in queries:
        indexed = index.lookup(address)
        oracle = exhaustive_features(streams, address)
        if indexed != oracle:
            mismatches.append({'address': address, 'indexed_count': len(indexed), 'oracle_count': len(oracle)})
    boundaries = []
    for stream in streams:
        first = site_feature(stream, 0)
        last = site_feature(stream, len(stream['addresses']) - 1)
        boundaries.append({'stream_id': stream['id'], 'first_previous_none': first[4] is None, 'last_following_none': last[5] is None})
    return {
        'stream_count': len(streams),
        'stream_lengths': {stream['id']: len(stream['addresses']) for stream in streams},
        'total_sites': sum(len(stream['addresses']) for stream in streams),
        'unique_addresses': len(index.by_address),
        'query_count': len(queries),
        'indexed_oracle_mismatch_count': len(mismatches),
        'all_indexed_queries_match_exhaustive': not mismatches,
        'all_boundary_checks_pass': all(item['first_previous_none'] and item['last_following_none'] for item in boundaries),
        'boundary_checks': boundaries,
        'shape_signature_count': len(index.shape_counts),
        'shape_signature_top10': [{'signature': repr(key), 'count': count} for key, count in index.shape_counts.most_common(10)],
        'exact_operation_counts': dict(index.operation_counts),
        'mismatch_sample': mismatches[:3],
    }


def image_domain(paths: list[Path]) -> list[dict[str, object]]:
    output = []
    for path in paths:
        with Image.open(path) as image:
            image = image.convert('RGB')
            width = 256
            height = round(image.height * width / image.width)
            image = image.resize((width, height), Image.Resampling.LANCZOS)
            raw = image.tobytes()
        addresses = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
        stream = {'id': 'raster', 'kind': 'image', 'width': width, 'height': height, 'addresses': addresses, 'native': addresses}
        result = validate([stream])
        output.append({'domain': 'image_rgb', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'replay_hash': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'sample': {'width': width, 'height': height}, 'analysis': result})
    return output


def audio_domain(path: Path, max_frames: int) -> dict[str, object]:
    with wave.open(str(path), 'rb') as wav:
        channels, width, rate, frames = wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes()
        if width != 2 or wav.getcomptype() != 'NONE':
            raise ValueError('expected uncompressed PCM16')
        used = min(frames, max_frames)
        raw = wav.readframes(used)
    samples = [int.from_bytes(raw[i:i + 2], 'little', signed=True) for i in range(0, len(raw), 2)]
    streams = []
    for channel in range(channels):
        native = samples[channel::channels]
        addresses = [audio_address(value) for value in native]
        if any(audio_sample(address) != value for address, value in zip(addresses, native)):
            raise AssertionError('audio mapping roundtrip failed')
        streams.append({'id': f'channel_{channel}', 'kind': 'line', 'addresses': addresses, 'native': native})
    return {'domain': 'audio_pcm16', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'raw_pcm_sha256': hashlib.sha256(raw).hexdigest(), 'replay_hash': hashlib.sha256(b''.join(address.to_bytes(3, 'big') for stream in streams for address in stream['addresses'])).hexdigest(), 'mapping_roundtrip': True, 'source_metadata': {'channels': channels, 'sample_width_bytes': width, 'sample_rate': rate, 'frames_available': frames, 'frames_used': used}, 'analysis': validate(streams)}


def puzzle_domain(path: Path) -> dict[str, object]:
    rows, values = [], set()
    with path.open(newline='') as handle:
        for row in csv.DictReader(handle):
            sequence = [int(value) for value in ast.literal_eval(row['starting_values'])] + [int(value) for value in ast.literal_eval(row['targets'])]
            rows.append(sequence)
            values.update(sequence)
            values.add(int(row['value_limit']))
    ordered = sorted(values)
    codebook = {value: ordinal for ordinal, value in enumerate(ordered)}
    streams = [{'id': f'row_{i}', 'kind': 'line', 'addresses': [codebook[value] for value in sequence], 'native': sequence} for i, sequence in enumerate(rows)]
    roundtrip = all(ordered[address] == value for stream in streams for address, value in zip(stream['addresses'], stream['native']))
    return {'domain': 'integer_puzzle_codebook', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'replay_hash': hashlib.sha256(b''.join(address.to_bytes(3, 'big') for stream in streams for address in stream['addresses'])).hexdigest(), 'mapping_roundtrip': roundtrip, 'rows': len(rows), 'unique_exact_values': len(values), 'analysis': validate(streams)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--images', nargs='+', type=Path, required=True)
    parser.add_argument('--audio', type=Path, required=True)
    parser.add_argument('--puzzles', type=Path, required=True)
    parser.add_argument('--max-audio-frames', type=int, default=300000)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    domains = image_domain([path.resolve() for path in args.images])
    domains.append(audio_domain(args.audio.resolve(), args.max_audio_frames))
    domains.append(puzzle_domain(args.puzzles.resolve()))
    result = {'format': FORMAT, 'method': {'real_sources_only': True, 'analysis_only': True, 'query_selection': 'deterministic observed addresses plus absent address', 'image_shape': 'exact four-neighbour raster mask and squared RGB geometry', 'line_shape': 'exact predecessor/successor presence and native integer deltas', 'stream_boundaries': 'never joined'}, 'domains': domains, 'all_mapping_roundtrips_pass': all(domain.get('mapping_roundtrip', True) for domain in domains), 'all_indexed_oracles_pass': all(domain['analysis']['all_indexed_queries_match_exhaustive'] for domain in domains), 'all_boundaries_pass': all(domain['analysis']['all_boundary_checks_pass'] for domain in domains)}
    result['all_checks_pass'] = result['all_mapping_roundtrips_pass'] and result['all_indexed_oracles_pass'] and result['all_boundaries_pass']
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': result['all_checks_pass'], 'domains': [{'domain': d['domain'], 'sites': d['analysis']['total_sites'], 'unique': d['analysis']['unique_addresses'], 'shape_signatures': d['analysis']['shape_signature_count']} for d in domains]}, indent=2))
    if not result['all_checks_pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
