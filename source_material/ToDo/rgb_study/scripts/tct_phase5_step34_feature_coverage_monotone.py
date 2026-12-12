#!/usr/bin/env python3
"""Step 34: feature coverage/collision analysis and a puzzle-native baseline.

Descriptive full-neighbourhood shape statistics are kept separate from the
causal context keys used for held-out transition diagnostics. No feature is
promoted to prediction ownership. Puzzle evaluation preserves row boundaries
and compares exact row-local observed-successor and native monotone-successor
rules against global frequency and literal coverage.
"""
from __future__ import annotations

import argparse
import ast
import bisect
import csv
import hashlib
import json
import wave
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image

FORMAT = 'C3R5-STEP34-FEATURE-COVERAGE-MONOTONE-JSON'
QUERY_LIMIT = 256
POSITION_MODULUS = 32


def audio_address(sample: int) -> int:
    value = sample + 32768
    return (value >> 8) << 8 | (value & 255)


def audio_sample(address: int) -> int:
    return (((address >> 8) & 255) << 8 | (address & 255)) - 32768


def rgb_sq(a: int, b: int) -> int:
    ar, ag, ab = a >> 16, (a >> 8) & 255, a & 255
    br, bg, bb = b >> 16, (b >> 8) & 255, b & 255
    return (ar - br) ** 2 + (ag - bg) ** 2 + (ab - bb) ** 2


def sample_even(items: list[tuple], limit: int = QUERY_LIMIT) -> list[tuple]:
    if len(items) <= limit:
        return items
    return [items[(i * len(items)) // limit] for i in range(limit)]


def image_causal_key(stream: dict[str, object], position: int) -> tuple:
    width = stream['width']
    x, y = position % width, position // width
    addresses = stream['addresses']
    left = addresses[position - 1] if x else None
    up = addresses[position - width] if y else None
    # Only sites available before the target in raster order are used.
    return ('image_causal', int(x > 0), int(y > 0), left, up, int(x == 0), int(y == 0))


def line_causal_key(stream: dict[str, object], position: int) -> tuple:
    addresses = stream['addresses']
    previous = addresses[position - 1] if position else None
    return ('line_causal', previous, position % POSITION_MODULUS, int(position == 0))


def causal_key(stream: dict[str, object], position: int) -> tuple:
    return image_causal_key(stream, position) if stream['kind'] == 'image' else line_causal_key(stream, position)


def full_shape_key(stream: dict[str, object], position: int) -> tuple:
    addresses = stream['addresses']
    value = addresses[position]
    previous = addresses[position - 1] if position else None
    following = addresses[position + 1] if position + 1 < len(addresses) else None
    if stream['kind'] == 'image':
        width, height = stream['width'], stream['height']
        x, y = position % width, position // width
        neighbours = []
        for dx, dy, bit in ((-1, 0, 1), (1, 0, 2), (0, -1, 4), (0, 1, 8)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height:
                neighbours.append((bit, addresses[ny * width + nx]))
        return ('image_full_shape', sum(bit for bit, _ in neighbours), tuple((bit, rgb_sq(value, other)) for bit, other in neighbours))
    native = stream['native'][position]
    previous_native = stream['native'][position - 1] if position else None
    following_native = stream['native'][position + 1] if position + 1 < len(stream['native']) else None
    return ('line_full_shape', int(previous is not None), int(following is not None), abs(native - previous_native) if previous_native is not None else None, abs(following_native - native) if following_native is not None else None)


def conditional_summary(train: list[tuple], test: list[tuple]) -> dict[str, object]:
    train_counts: dict[tuple, Counter[int]] = defaultdict(Counter)
    for key, target in train:
        train_counts[key][target] += 1
    covered = hits = 0
    top1_numerator = top1_denominator = 0
    collisions = Counter()
    for key, actual in test:
        counter = train_counts.get(key)
        if counter:
            covered += 1
            ordered = sorted(counter, key=lambda value: (-counter[value], value))
            if actual in counter:
                hits += 1
            top1_numerator += counter[ordered[0]]
            top1_denominator += sum(counter.values())
    for counter in train_counts.values():
        collisions[len(counter)] += 1
    return {
        'train_contexts': len(train_counts),
        'test_queries': len(test),
        'test_context_coverage': {'numerator': covered, 'denominator': len(test)},
        'target_hits_when_context_seen': {'numerator': hits, 'denominator': covered},
        'top1_training_concentration': {'numerator': top1_numerator, 'denominator': top1_denominator},
        'contexts_by_distinct_target_count': {str(k): v for k, v in sorted(collisions.items())},
    }


def domain_analysis(streams: list[dict[str, object]]) -> dict[str, object]:
    train_pairs_causal, test_pairs_causal = [], []
    train_pairs_shape, test_pairs_shape = [], []
    available_transitions = 0
    for stream in streams:
        split = len(stream['addresses']) // 2
        for position in range(1, split):
            train_pairs_causal.append((causal_key(stream, position - 1), stream['addresses'][position]))
            train_pairs_shape.append((full_shape_key(stream, position - 1), stream['addresses'][position]))
        for position in range(split + 1, len(stream['addresses'])):
            test_pairs_causal.append((causal_key(stream, position - 1), stream['addresses'][position]))
            test_pairs_shape.append((full_shape_key(stream, position - 1), stream['addresses'][position]))
            available_transitions += 1
    sampled_causal = sample_even(test_pairs_causal)
    sampled_shape = sample_even(test_pairs_shape)
    causal = conditional_summary(train_pairs_causal, sampled_causal)
    shape = conditional_summary(train_pairs_shape, sampled_shape)
    train_addresses = {stream['addresses'][position] for stream in streams for position in range(len(stream['addresses']) // 2)}
    test_targets = [target for _key, target in sampled_causal]
    return {
        'streams': len(streams),
        'train_sites': sum(len(s['addresses']) // 2 for s in streams),
        'test_transitions_available': available_transitions,
        'metric_queries_sampled': len(sampled_causal),
        'training_address_coverage_of_sampled_targets': {'numerator': sum(target in train_addresses for target in test_targets), 'denominator': len(test_targets)},
        'causal_context_diagnostic': causal,
        'full_shape_diagnostic_noncausal': shape,
        'interpretation': 'full_shape_diagnostic_noncausal is descriptive only; causal_context_diagnostic is the only feature result eligible for later causal validation',
    }


def load_images(paths: list[Path]) -> list[dict[str, object]]:
    result = []
    for path in paths:
        with Image.open(path) as image:
            image = image.convert('RGB')
            width = 256
            height = round(image.height * width / image.width)
            image = image.resize((width, height), Image.Resampling.LANCZOS)
            raw = image.tobytes()
        addresses = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
        result.append({'domain': 'image_rgb', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'replay_hash': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'streams': [{'id': 'raster', 'kind': 'image', 'width': width, 'height': height, 'addresses': addresses, 'native': addresses}]})
    return result


def load_audio(path: Path, max_frames: int) -> dict[str, object]:
    with wave.open(str(path), 'rb') as wav:
        channels, width, rate, frames = wav.getnchannels(), wav.getsampwidth(), wav.getframerate(), wav.getnframes()
        if width != 2 or wav.getcomptype() != 'NONE':
            raise ValueError('expected PCM16')
        used = min(frames, max_frames)
        raw = wav.readframes(used)
    samples = [int.from_bytes(raw[i:i + 2], 'little', signed=True) for i in range(0, len(raw), 2)]
    streams = []
    for channel in range(channels):
        native = samples[channel::channels]
        addresses = [audio_address(value) for value in native]
        if any(audio_sample(address) != value for address, value in zip(addresses, native)):
            raise AssertionError('audio roundtrip failed')
        streams.append({'id': f'channel_{channel}', 'kind': 'line', 'addresses': addresses, 'native': native})
    return {'domain': 'audio_pcm16', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'raw_pcm_sha256': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'streams': streams, 'source_metadata': {'channels': channels, 'sample_rate': rate, 'frames_used': used}}


def load_puzzles(path: Path) -> dict[str, object]:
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
    return {'domain': 'integer_puzzle_codebook', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'mapping_roundtrip': all(ordered[address] == value for stream in streams for address, value in zip(stream['addresses'], stream['native'])), 'streams': streams, 'rows': len(rows), 'unique_exact_values': len(values)}


def puzzle_monotone_baseline(domain: dict[str, object]) -> dict[str, object]:
    rows = domain['streams']
    train_rows, test_rows = [], []
    for stream in rows:
        split = len(stream['native']) // 2
        train_rows.append(stream['native'][:split])
        test_rows.append(stream['native'][split:])
    global_counts = Counter(value for row in train_rows for value in row)
    global_top = {value for value, _count in sorted(global_counts.items(), key=lambda item: (-item[1], item[0]))[:256]}
    row_successors = defaultdict(Counter)
    row_values = []
    for row in train_rows:
        row_values.append(sorted(set(row)))
        for previous, current in zip(row, row[1:]):
            row_successors[previous][current] += 1
    totals = {'transitions': 0, 'global_hits': 0, 'row_relation_hits': 0, 'monotone_successor_hits': 0, 'monotone_successor_available': 0, 'train_value_coverage': 0}
    for train, test, values in zip(train_rows, test_rows, row_values):
        previous = train[-1] if train else None
        for actual in test:
            if previous is None:
                previous = actual
                continue
            totals['transitions'] += 1
            totals['global_hits'] += actual in global_top
            relation = row_successors.get(previous, Counter())
            totals['row_relation_hits'] += actual in relation
            index = bisect.bisect_right(values, previous)
            if index < len(values):
                totals['monotone_successor_available'] += 1
                totals['monotone_successor_hits'] += actual == values[index]
            totals['train_value_coverage'] += actual in set(values)
            previous = actual
    d = totals['transitions']
    return {'candidate_limit': 256, 'row_boundaries_preserved': True, 'transitions': d, 'global_frequency_hits': {'numerator': totals['global_hits'], 'denominator': d}, 'row_local_relation_hits': {'numerator': totals['row_relation_hits'], 'denominator': d}, 'row_local_monotone_successor_hits': {'numerator': totals['monotone_successor_hits'], 'denominator': totals['monotone_successor_available']}, 'monotone_successor_available': {'numerator': totals['monotone_successor_available'], 'denominator': d}, 'heldout_value_in_row_training_set': {'numerator': totals['train_value_coverage'], 'denominator': d}, 'interpretation': 'exact native integer successor baseline; no semantic RGB claim'}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--images', nargs='+', type=Path, required=True)
    parser.add_argument('--audio', type=Path, required=True)
    parser.add_argument('--puzzles', type=Path, required=True)
    parser.add_argument('--max-audio-frames', type=int, default=300000)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    domains = []
    for domain in load_images([p.resolve() for p in args.images]):
        domains.append({k: v for k, v in domain.items() if k != 'streams'} | {'analysis': domain_analysis(domain['streams'])})
    audio = load_audio(args.audio.resolve(), args.max_audio_frames)
    domains.append({k: v for k, v in audio.items() if k != 'streams'} | {'analysis': domain_analysis(audio['streams'])})
    puzzles = load_puzzles(args.puzzles.resolve())
    domains.append({k: v for k, v in puzzles.items() if k != 'streams'} | {'analysis': domain_analysis(puzzles['streams']), 'native_monotone_baseline': puzzle_monotone_baseline(puzzles)})
    result = {'format': FORMAT, 'method': {'real_sources_only': True, 'split': 'each stream midpoint; no cross-stream transitions', 'query_limit': QUERY_LIMIT, 'position_modulus': POSITION_MODULUS, 'full_shape_is_predictive': False, 'monotone_rule': 'row-local smallest observed training value strictly greater than previous native value'}, 'domains': domains, 'all_mapping_roundtrips_pass': all(d.get('mapping_roundtrip', True) for d in domains), 'production_change': False}
    result['all_checks_pass'] = result['all_mapping_roundtrips_pass']
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': result['all_checks_pass'], 'domains': [{'domain': d['domain'], 'causal_coverage': d['analysis']['causal_context_diagnostic']['test_context_coverage'], 'shape_contexts': d['analysis']['full_shape_diagnostic_noncausal']['train_contexts']} for d in domains]}, indent=2))


if __name__ == '__main__':
    main()
