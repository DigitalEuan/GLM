#!/usr/bin/env python3
"""Step 35: rolling/prequential coverage analysis on real CubeCode streams.

At each fixed rational checkpoint, only the stream prefix before the next block
is training history. The next block is evaluated prequentially without updating
within the block. Streams, channels, and puzzle rows remain independent.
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

FORMAT = 'C3R5-STEP35-ROLLING-PREQUENTIAL-COVERAGE-JSON'
CHECKPOINT_DENOMINATOR = 8
MAX_CANDIDATES = 256


def audio_address(sample: int) -> int:
    shifted = sample + 32768
    return (shifted >> 8) << 8 | (shifted & 255)


def audio_sample(address: int) -> int:
    return (((address >> 8) & 255) << 8 | (address & 255)) - 32768


def fraction(numerator: int, denominator: int) -> dict[str, int]:
    return {'numerator': numerator, 'denominator': denominator}


def top_values(counter: Counter[int]) -> set[int]:
    return {value for value, _count in sorted(counter.items(), key=lambda item: (-item[1], item[0]))[:MAX_CANDIDATES]}


def checkpoint_points(length: int) -> list[int]:
    return [(length * k) // CHECKPOINT_DENOMINATOR for k in range(CHECKPOINT_DENOMINATOR + 1)]


def evaluate_block(addresses: list[int], native: list[int], train_end: int, test_end: int, kind: str) -> dict[str, object]:
    train_addresses = set(addresses[:train_end])
    global_counts = Counter(addresses[:train_end])
    successors: dict[int, Counter[int]] = defaultdict(Counter)
    for previous, current in zip(addresses[:train_end], addresses[1:train_end]):
        successors[previous][current] += 1
    global_top = top_values(global_counts)
    transitions = max(0, test_end - train_end)
    totals = Counter()
    monotone_available = 0
    monotone_hits = 0
    sorted_train_native = sorted(set(native[:train_end]))
    # The prefix has ``train_end`` items and the next half-open block is
    # [train_end, test_end); its first target uses the final prefix item.
    for position in range(train_end, test_end):
        previous = addresses[position - 1]
        actual = addresses[position]
        totals['target_address_coverage'] += actual in train_addresses
        totals['predecessor_context_coverage'] += previous in successors
        totals['relation_hits'] += actual in successors.get(previous, Counter())
        totals['global_frequency_hits'] += actual in global_top
        if kind == 'puzzle':
            previous_native = native[position - 1]
            index = bisect.bisect_right(sorted_train_native, previous_native)
            if index < len(sorted_train_native):
                monotone_available += 1
                monotone_hits += native[position] == sorted_train_native[index]
    result = {
        'train_prefix_length': train_end,
        'test_block_start_position': train_end + 1,
        'test_block_end_position': test_end,
        'test_transitions': transitions,
        'train_unique_addresses': len(train_addresses),
        'train_predecessor_contexts': len(successors),
        'target_address_coverage': fraction(totals['target_address_coverage'], transitions),
        'predecessor_context_coverage': fraction(totals['predecessor_context_coverage'], transitions),
        'relation_top256_hits': fraction(totals['relation_hits'], transitions),
        'global_frequency_top256_hits': fraction(totals['global_frequency_hits'], transitions),
    }
    if kind == 'puzzle':
        result['native_monotone_successor_available'] = fraction(monotone_available, transitions)
        result['native_monotone_successor_hits_when_available'] = fraction(monotone_hits, monotone_available)
    return result


def evaluate_stream(stream: dict[str, object]) -> dict[str, object]:
    addresses, native, kind = stream['addresses'], stream['native'], stream['kind']
    points = checkpoint_points(len(addresses))
    blocks = []
    for checkpoint_index in range(1, CHECKPOINT_DENOMINATOR):
        train_end, test_end = points[checkpoint_index], points[checkpoint_index + 1]
        if test_end > train_end + 1:
            block = evaluate_block(addresses, native, train_end, test_end, kind)
            block['checkpoint'] = fraction(checkpoint_index, CHECKPOINT_DENOMINATOR)
            block['next_checkpoint'] = fraction(checkpoint_index + 1, CHECKPOINT_DENOMINATOR)
            blocks.append(block)
    return {'stream_id': stream['id'], 'length': len(addresses), 'blocks': blocks}


def aggregate_blocks(streams: list[dict[str, object]]) -> list[dict[str, object]]:
    output = []
    for checkpoint_index in range(1, CHECKPOINT_DENOMINATOR):
        selected = []
        for stream in streams:
            points = checkpoint_points(len(stream['addresses']))
            train_end, test_end = points[checkpoint_index], points[checkpoint_index + 1]
            if test_end > train_end + 1:
                selected.append(evaluate_block(stream['addresses'], stream['native'], train_end, test_end, stream['kind']))
        totals = Counter()
        denominators = Counter()
        for block in selected:
            for metric in ('target_address_coverage', 'predecessor_context_coverage', 'relation_top256_hits', 'global_frequency_top256_hits'):
                totals[metric] += block[metric]['numerator']
                denominators[metric] += block[metric]['denominator']
            if 'native_monotone_successor_available' in block:
                totals['native_monotone_successor_available'] += block['native_monotone_successor_available']['numerator']
                denominators['native_monotone_successor_available'] += block['native_monotone_successor_available']['denominator']
                totals['native_monotone_successor_hits_when_available'] += block['native_monotone_successor_hits_when_available']['numerator']
                denominators['native_monotone_successor_hits_when_available'] += block['native_monotone_successor_hits_when_available']['denominator']
        aggregate = {'checkpoint': fraction(checkpoint_index, CHECKPOINT_DENOMINATOR), 'next_checkpoint': fraction(checkpoint_index + 1, CHECKPOINT_DENOMINATOR), 'streams_evaluated': len(selected), 'metrics': {metric: fraction(totals[metric], denominators[metric]) for metric in denominators}}
        output.append(aggregate)
    return output


def image_domains(paths: list[Path]) -> list[dict[str, object]]:
    result = []
    for path in paths:
        with Image.open(path) as image:
            image = image.convert('RGB')
            width = 256
            height = round(image.height * width / image.width)
            image = image.resize((width, height), Image.Resampling.LANCZOS)
            raw = image.tobytes()
        addresses = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
        streams = [{'id': 'raster', 'kind': 'image', 'addresses': addresses, 'native': addresses}]
        result.append({'domain': 'image_rgb', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'replay_hash': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'stream_results': [evaluate_stream(stream) for stream in streams], 'rolling_aggregate': aggregate_blocks(streams)})
    return result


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
            raise AssertionError('audio mapping failed')
        streams.append({'id': f'channel_{channel}', 'kind': 'audio', 'addresses': addresses, 'native': native})
    return {'domain': 'audio_pcm16', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'raw_pcm_sha256': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'source_metadata': {'channels': channels, 'sample_rate': rate, 'frames_used': used}, 'stream_results': [evaluate_stream(stream) for stream in streams], 'rolling_aggregate': aggregate_blocks(streams)}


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
    streams = [{'id': f'row_{i}', 'kind': 'puzzle', 'addresses': [codebook[value] for value in sequence], 'native': sequence} for i, sequence in enumerate(rows)]
    roundtrip = all(ordered[address] == value for stream in streams for address, value in zip(stream['addresses'], stream['native']))
    return {'domain': 'integer_puzzle_codebook', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'mapping_roundtrip': roundtrip, 'rows': len(rows), 'unique_exact_values': len(values), 'stream_results': [evaluate_stream(stream) for stream in streams], 'rolling_aggregate': aggregate_blocks(streams)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--images', nargs='+', type=Path, required=True)
    parser.add_argument('--audio', type=Path, required=True)
    parser.add_argument('--puzzles', type=Path, required=True)
    parser.add_argument('--max-audio-frames', type=int, default=300000)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    domains = image_domains([path.resolve() for path in args.images])
    domains.append(audio_domain(args.audio.resolve(), args.max_audio_frames))
    domains.append(puzzle_domain(args.puzzles.resolve()))
    result = {'format': FORMAT, 'method': {'real_sources_only': True, 'checkpoint_denominator': CHECKPOINT_DENOMINATOR, 'candidate_limit': MAX_CANDIDATES, 'protocol': 'prefix before each block is frozen training history; no within-block updates', 'stream_boundaries': 'channels, rows, and raster streams are never joined'}, 'domains': domains, 'all_mapping_roundtrips_pass': all(domain.get('mapping_roundtrip', True) for domain in domains), 'production_change': False}
    result['all_checks_pass'] = result['all_mapping_roundtrips_pass']
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': result['all_checks_pass'], 'domains': [{'domain': d['domain'], 'checkpoints': len(d['rolling_aggregate'])} for d in domains]}, indent=2))


if __name__ == '__main__':
    main()
