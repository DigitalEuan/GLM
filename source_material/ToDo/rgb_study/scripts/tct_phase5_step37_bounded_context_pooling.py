#!/usr/bin/env python3
"""Step 37: bounded context pooling without cross-stream transitions.

Strict mode builds one predecessor table per stream. Pooled mode combines
within-stream training edges from all streams at the same checkpoint; it never
creates an edge across a boundary. Pooled-only hits are split into evidence
available in the current stream and evidence available only from another
stream, making the domain-sharing assumption explicit.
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

FORMAT = 'C3R5-STEP37-BOUNDED-CONTEXT-POOLING-JSON'
CHECKPOINT_DENOMINATOR = 8
MAX_CANDIDATES = 256


def audio_address(sample: int) -> int:
    value = sample + 32768
    return (value >> 8) << 8 | (value & 255)


def audio_sample(address: int) -> int:
    return (((address >> 8) & 255) << 8 | (address & 255)) - 32768


def fraction(numerator: int, denominator: int) -> dict[str, int]:
    return {'numerator': numerator, 'denominator': denominator}


def ordered(counter: Counter[int]) -> list[int]:
    return [value for value, _count in sorted(counter.items(), key=lambda item: (-item[1], item[0]))[:MAX_CANDIDATES]]


def points(length: int) -> list[int]:
    return [(length * k) // CHECKPOINT_DENOMINATOR for k in range(CHECKPOINT_DENOMINATOR + 1)]


def build_stream_relation(stream: dict[str, object], train_end: int) -> dict[int, Counter[int]]:
    counts: dict[int, Counter[int]] = defaultdict(Counter)
    addresses = stream['addresses']
    for previous, current in zip(addresses[:train_end], addresses[1:train_end]):
        counts[previous][current] += 1
    return counts


def combine_relations(relations: list[tuple[str, dict[int, Counter[int]]]]) -> tuple[dict[int, Counter[int]], dict[tuple[int, int], set[str]]]:
    combined: dict[int, Counter[int]] = defaultdict(Counter)
    edge_sources: dict[tuple[int, int], set[str]] = defaultdict(set)
    for stream_id, relation in relations:
        for previous, targets in relation.items():
            for target, count in targets.items():
                combined[previous][target] += count
                edge_sources[(previous, target)].add(stream_id)
    return combined, edge_sources


def evaluate_queries(stream: dict[str, object], train_end: int, test_end: int, strict: dict[int, Counter[int]], pooled: dict[int, Counter[int]], edge_sources: dict[tuple[int, int], set[str]]) -> dict[str, object]:
    totals = Counter()
    transitions = test_end - train_end
    for position in range(train_end, test_end):
        previous, actual = stream['addresses'][position - 1], stream['addresses'][position]
        strict_candidates = ordered(strict.get(previous, Counter()))
        pooled_candidates = ordered(pooled.get(previous, Counter()))
        strict_hit = actual in strict_candidates
        pooled_hit = actual in pooled_candidates
        totals['strict_hits'] += strict_hit
        totals['pooled_hits'] += pooled_hit
        totals['strict_contexts'] += previous in strict
        totals['pooled_contexts'] += previous in pooled
        totals['pooled_only_hits'] += pooled_hit and not strict_hit
        sources = edge_sources.get((previous, actual), set())
        totals['pooled_other_stream_only_hits'] += pooled_hit and not strict_hit and bool(sources - {stream['id']})
        totals['pooled_current_stream_evidence_hits'] += pooled_hit and bool(stream['id'] in sources)
    return {'transitions': transitions, 'strict_relation_hits': fraction(totals['strict_hits'], transitions), 'pooled_relation_hits': fraction(totals['pooled_hits'], transitions), 'strict_context_coverage': fraction(totals['strict_contexts'], transitions), 'pooled_context_coverage': fraction(totals['pooled_contexts'], transitions), 'pooled_only_hits': fraction(totals['pooled_only_hits'], transitions), 'pooled_other_stream_only_hits': fraction(totals['pooled_other_stream_only_hits'], transitions), 'pooled_hits_with_current_stream_evidence': fraction(totals['pooled_current_stream_evidence_hits'], transitions)}


def aggregate_checkpoint(streams: list[dict[str, object]], checkpoint_index: int) -> dict[str, object]:
    per_stream = []
    relations = []
    for stream in streams:
        p = points(len(stream['addresses']))
        train_end, test_end = p[checkpoint_index], p[checkpoint_index + 1]
        if test_end > train_end:
            relation = build_stream_relation(stream, train_end)
            relations.append((stream['id'], relation))
            per_stream.append((stream, train_end, test_end, relation))
    pooled, edge_sources = combine_relations(relations)
    totals = Counter()
    denominators = Counter()
    for stream, train_end, test_end, strict in per_stream:
        result = evaluate_queries(stream, train_end, test_end, strict, pooled, edge_sources)
        for key, value in result.items():
            if key == 'transitions':
                totals[key] += value
            else:
                totals[key + '_numerator'] += value['numerator']
                denominators[key] += value['denominator']
    metrics = {key: fraction(totals[key + '_numerator'], denominators[key]) for key in denominators}
    return {'checkpoint': fraction(checkpoint_index, CHECKPOINT_DENOMINATOR), 'next_checkpoint': fraction(checkpoint_index + 1, CHECKPOINT_DENOMINATOR), 'streams_evaluated': len(per_stream), 'pooled_training_edge_types': sum(len(counter) for _sid, relation in relations for counter in relation.values()), 'metrics': metrics}


def analyze(streams: list[dict[str, object]]) -> list[dict[str, object]]:
    return [aggregate_checkpoint(streams, checkpoint) for checkpoint in range(1, CHECKPOINT_DENOMINATOR)]


def image_domains(paths: list[Path]) -> list[dict[str, object]]:
    output = []
    for path in paths:
        with Image.open(path) as image:
            image = image.convert('RGB')
            width = 256
            height = round(image.height * width / image.width)
            image = image.resize((width, height), Image.Resampling.LANCZOS)
            raw = image.tobytes()
        addresses = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
        streams = [{'id': 'raster', 'addresses': addresses}]
        output.append({'domain': 'image_rgb', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'replay_hash': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'rolling_pooling': analyze(streams)})
    return output


def audio_domain(path: Path, max_frames: int) -> dict[str, object]:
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
            raise AssertionError('audio mapping failed')
        streams.append({'id': f'channel_{channel}', 'addresses': addresses})
    return {'domain': 'audio_pcm16', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'raw_pcm_sha256': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'rolling_pooling': analyze(streams), 'source_metadata': {'channels': channels, 'sample_rate': rate, 'frames_used': used}}


def puzzle_domain(path: Path, max_rows: int | None = None) -> dict[str, object]:
    rows, values = [], set()
    with path.open(newline='') as handle:
        for row_index, row in enumerate(csv.DictReader(handle)):
            if max_rows is not None and row_index >= max_rows:
                break
            sequence = [int(value) for value in ast.literal_eval(row['starting_values'])] + [int(value) for value in ast.literal_eval(row['targets'])]
            rows.append(sequence)
            values.update(sequence)
            values.add(int(row['value_limit']))
    ordered_values = sorted(values)
    codebook = {value: ordinal for ordinal, value in enumerate(ordered_values)}
    streams = [{'id': f'row_{i}', 'addresses': [codebook[value] for value in sequence], 'native': sequence} for i, sequence in enumerate(rows)]
    mapping_roundtrip = all(ordered_values[address] == value for stream in streams for address, value in zip(stream['addresses'], stream['native']))
    return {'domain': 'integer_puzzle_codebook', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'mapping_roundtrip': mapping_roundtrip, 'rolling_pooling': analyze(streams), 'rows': len(rows), 'unique_exact_values': len(values)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--images', nargs='+', type=Path, required=True)
    parser.add_argument('--audio', type=Path, required=True)
    parser.add_argument('--puzzles', type=Path, required=True)
    parser.add_argument('--max-audio-frames', type=int, default=300000)
    parser.add_argument('--max-puzzle-rows', type=int, default=None)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    domains = image_domains([path.resolve() for path in args.images])
    domains.append(audio_domain(args.audio.resolve(), args.max_audio_frames))
    domains.append(puzzle_domain(args.puzzles.resolve(), args.max_puzzle_rows))
    result = {'format': FORMAT, 'method': {'real_sources_only': True, 'checkpoint_denominator': CHECKPOINT_DENOMINATOR, 'candidate_limit': MAX_CANDIDATES, 'strict_mode': 'one predecessor table per stream', 'pooled_mode': 'combine only within-stream prefix edges from all streams at the same checkpoint; never synthesize boundary edges', 'pooled_only_split': 'pooled hits are labelled when evidence exists only in another stream'}, 'domains': domains, 'all_mapping_roundtrips_pass': all(domain.get('mapping_roundtrip', True) for domain in domains), 'production_change': False}
    result['all_checks_pass'] = result['all_mapping_roundtrips_pass']
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': result['all_checks_pass'], 'domains': [{'domain': d['domain'], 'checkpoints': len(d['rolling_pooling'])} for d in domains]}, indent=2))


if __name__ == '__main__':
    main()
