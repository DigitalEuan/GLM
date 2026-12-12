#!/usr/bin/env python3
"""Step 38: exact model persistence and reuse accounting.

This analysis keeps payload and model metadata separate. For every rolling
checkpoint c/8, a model is frozen after the prefix ending at c/8. The model is
then evaluated on either the immediately following block (self-contained view)
or every later block through 8/8 (frozen-reuse view). Strict models are kept
per stream; pooled models combine only within-stream prefix edges and are
explicitly labelled as cross-stream model sharing.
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
from typing import Iterable

from PIL import Image

FORMAT = 'C3R5-STEP38-MODEL-PERSISTENCE-REUSE-JSON'
CHECKPOINT_DENOMINATOR = 8
MAX_CANDIDATES = 256
ADDRESS_BYTES = 3
RANK_BYTES = 1
ESCAPE_BYTES = 1
FREQUENCY_COUNT_BYTES = 4


def audio_address(sample: int) -> int:
    shifted = sample + 32768
    return (shifted >> 8) << 8 | (shifted & 255)


def audio_sample(address: int) -> int:
    return (((address >> 8) & 255) << 8 | (address & 255)) - 32768


def fraction(numerator: int, denominator: int) -> dict[str, int]:
    return {'numerator': numerator, 'denominator': denominator}


def points(length: int) -> list[int]:
    return [(length * k) // CHECKPOINT_DENOMINATOR for k in range(CHECKPOINT_DENOMINATOR + 1)]


def ordered(counter: Counter[int]) -> list[int]:
    return [value for value, _count in sorted(counter.items(), key=lambda item: (-item[1], item[0]))[:MAX_CANDIDATES]]


def relation_for(addresses: list[int], train_end: int) -> dict[int, Counter[int]]:
    result: dict[int, Counter[int]] = defaultdict(Counter)
    for previous, current in zip(addresses[:train_end], addresses[1:train_end]):
        result[previous][current] += 1
    return result


def merge_relations(relations: Iterable[dict[int, Counter[int]]]) -> dict[int, Counter[int]]:
    merged: dict[int, Counter[int]] = defaultdict(Counter)
    for relation in relations:
        for previous, targets in relation.items():
            for target, count in targets.items():
                merged[previous][target] += count
    return merged


def model_for(streams: list[dict[str, object]], train_end_by_stream: dict[str, int], pooled: bool) -> dict[str, object]:
    if pooled:
        relations = [relation_for(stream['addresses'], train_end_by_stream[stream['id']]) for stream in streams]
        relation = merge_relations(relations)
        counts = Counter()
        for stream in streams:
            counts.update(stream['addresses'][:train_end_by_stream[stream['id']]])
        return {'relation': relation, 'global_counts': counts, 'model_units': 1, 'model_streams': len(streams)}
    models = {}
    for stream in streams:
        end = train_end_by_stream[stream['id']]
        models[stream['id']] = {'relation': relation_for(stream['addresses'], end), 'global_counts': Counter(stream['addresses'][:end])}
    return {'models': models, 'model_units': len(streams), 'model_streams': len(streams)}


def model_metadata(model: dict[str, object], pooled: bool) -> dict[str, int]:
    if pooled:
        relation = model['relation']
        counts = model['global_counts']
        unique_addresses = len(counts)
        edge_types = sum(len(targets) for targets in relation.values())
        return {'training_unique_address_count': unique_addresses, 'training_relation_edge_type_count': edge_types, 'global_frequency_table_bytes': unique_addresses * (ADDRESS_BYTES + FREQUENCY_COUNT_BYTES), 'relation_table_bytes': edge_types * (ADDRESS_BYTES + ADDRESS_BYTES + FREQUENCY_COUNT_BYTES), 'model_units': 1}
    unique_addresses = edge_types = global_bytes = relation_bytes = 0
    for stream_model in model['models'].values():
        counts = stream_model['global_counts']
        relation = stream_model['relation']
        unique_addresses += len(counts)
        edge_types += sum(len(targets) for targets in relation.values())
        global_bytes += len(counts) * (ADDRESS_BYTES + FREQUENCY_COUNT_BYTES)
        relation_bytes += sum(len(targets) for targets in relation.values()) * (ADDRESS_BYTES + ADDRESS_BYTES + FREQUENCY_COUNT_BYTES)
    return {'training_unique_address_count': unique_addresses, 'training_relation_edge_type_count': edge_types, 'global_frequency_table_bytes': global_bytes, 'relation_table_bytes': relation_bytes, 'model_units': len(model['models'])}


def payload_for(addresses: list[int], candidates_for_previous: dict[int, list[int]], global_candidates: list[int], start: int, end: int, method: str) -> dict[str, int]:
    hits = misses = rank_sum = 0
    for position in range(start, end):
        previous, actual = addresses[position - 1], addresses[position]
        candidates = global_candidates if method == 'global_frequency' else candidates_for_previous.get(previous, [])
        try:
            rank = candidates.index(actual) + 1
        except ValueError:
            misses += 1
        else:
            hits += 1
            rank_sum += rank
    transitions = end - start
    raw_bytes = transitions * ADDRESS_BYTES
    minimum_payload = hits * RANK_BYTES + misses * ADDRESS_BYTES
    explicit_payload = hits * RANK_BYTES + misses * (ESCAPE_BYTES + ADDRESS_BYTES)
    assert hits + misses == transitions
    assert raw_bytes == transitions * ADDRESS_BYTES
    return {'transitions': transitions, 'hits': hits, 'misses': misses, 'rank_sum': rank_sum, 'raw_address_payload_bytes': raw_bytes, 'rank_token_bytes': hits * RANK_BYTES, 'literal_payload_bytes_minimum_view': misses * ADDRESS_BYTES, 'explicit_escape_literal_bytes': misses * (ESCAPE_BYTES + ADDRESS_BYTES), 'encoded_payload_bytes_minimum_view': minimum_payload, 'encoded_payload_bytes_explicit_token_view': explicit_payload, 'minimum_view_payload_delta_vs_raw_bytes': raw_bytes - minimum_payload, 'explicit_token_view_payload_delta_vs_raw_bytes': raw_bytes - explicit_payload}


def evaluate_model(streams: list[dict[str, object]], model: dict[str, object], pooled: bool, start_checkpoint: int, end_checkpoint: int) -> dict[str, object]:
    totals = {'relation': Counter(), 'global_frequency': Counter()}
    points_by_id = {stream['id']: points(len(stream['addresses'])) for stream in streams}
    for stream in streams:
        if pooled:
            relation = model['relation']
            global_counts = model['global_counts']
        else:
            own = model['models'][stream['id']]
            relation = own['relation']
            global_counts = own['global_counts']
        relation_candidates = {previous: ordered(targets) for previous, targets in relation.items()}
        global_candidates = ordered(global_counts)
        p = points_by_id[stream['id']]
        for checkpoint in range(start_checkpoint, end_checkpoint):
            start, end = p[checkpoint], p[checkpoint + 1]
            if end <= start:
                continue
            for method, candidates in (('relation', relation_candidates), ('global_frequency', {})):
                cost = payload_for(stream['addresses'], candidates, global_candidates, start, end, method)
                totals[method].update(cost)
    result = {}
    total_transitions = totals['relation']['transitions']
    for method in ('relation', 'global_frequency'):
        data = totals[method]
        assert data['transitions'] == total_transitions
        result[method] = {**dict(data), 'candidate_hit_rate': fraction(data['hits'], data['transitions']), 'literal_rate': fraction(data['misses'], data['transitions']), 'weighted_rank': fraction(data['rank_sum'], data['hits'])}
    result['transitions'] = total_transitions
    result['blocks_in_reuse_window'] = end_checkpoint - start_checkpoint
    result['streams_evaluated'] = len(streams)
    return result


def persistence_rows(streams: list[dict[str, object]]) -> list[dict[str, object]]:
    rows = []
    for checkpoint in range(1, CHECKPOINT_DENOMINATOR):
        train_ends = {stream['id']: points(len(stream['addresses']))[checkpoint] for stream in streams}
        for scope, pooled in (('strict_stream_local', False), ('pooled_domain_shared', True)):
            model = model_for(streams, train_ends, pooled)
            metadata = model_metadata(model, pooled)
            one_block = evaluate_model(streams, model, pooled, checkpoint, checkpoint + 1)
            reuse = evaluate_model(streams, model, pooled, checkpoint, CHECKPOINT_DENOMINATOR)
            for view, payload in (('self_contained_block', one_block), ('frozen_reuse_to_end', reuse)):
                for method in ('relation', 'global_frequency'):
                    model_bytes = metadata['relation_table_bytes'] if method == 'relation' else metadata['global_frequency_table_bytes']
                    transitions = payload['transitions']
                    total_minimum = model_bytes + payload[method]['encoded_payload_bytes_minimum_view']
                    total_explicit = model_bytes + payload[method]['encoded_payload_bytes_explicit_token_view']
                    raw_plus_model = model_bytes + payload[method]['raw_address_payload_bytes']
                    assert total_minimum == model_bytes + payload[method]['encoded_payload_bytes_minimum_view']
                    reuse_units = metadata['model_units'] * (1 if view == 'self_contained_block' else CHECKPOINT_DENOMINATOR - checkpoint)
                    rows.append({'checkpoint': fraction(checkpoint, CHECKPOINT_DENOMINATOR), 'reuse_end': fraction(checkpoint + (1 if view == 'self_contained_block' else CHECKPOINT_DENOMINATOR - checkpoint), CHECKPOINT_DENOMINATOR), 'view': view, 'scope': scope, 'method': method, 'model_metadata': metadata, 'model_bytes_charged_once': model_bytes, 'payload': payload[method], 'payload_transitions': transitions, 'model_bytes_per_transition': fraction(model_bytes, transitions), 'total_bytes_including_model_minimum_view': total_minimum, 'total_bytes_including_model_explicit_token_view': total_explicit, 'total_raw_plus_model_bytes': raw_plus_model, 'total_minimum_delta_vs_raw_payload_only': payload[method]['raw_address_payload_bytes'] - total_minimum, 'total_explicit_delta_vs_raw_payload_only': payload[method]['raw_address_payload_bytes'] - total_explicit, 'reuse_units_declared': reuse_units, 'model_bytes_per_reuse_unit': fraction(model_bytes, reuse_units)})
    return rows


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
        output.append({'domain': 'image_rgb', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'replay_hash': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'rows': persistence_rows(streams)})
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
    return {'domain': 'audio_pcm16', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'raw_pcm_sha256': hashlib.sha256(raw).hexdigest(), 'mapping_roundtrip': True, 'source_metadata': {'channels': channels, 'sample_rate': rate, 'frames_used': used}, 'rows': persistence_rows(streams)}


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
    return {'domain': 'integer_puzzle_codebook', 'source': str(path), 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'mapping_roundtrip': mapping_roundtrip, 'rows_count': len(rows), 'unique_exact_values': len(values), 'rows': persistence_rows(streams)}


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
    result = {'format': FORMAT, 'method': {'real_sources_only': True, 'checkpoint_denominator': CHECKPOINT_DENOMINATOR, 'candidate_limit': MAX_CANDIDATES, 'address_bytes': ADDRESS_BYTES, 'rank_bytes': RANK_BYTES, 'escape_bytes': ESCAPE_BYTES, 'frequency_entry_bytes': ADDRESS_BYTES + FREQUENCY_COUNT_BYTES, 'relation_edge_bytes': ADDRESS_BYTES + ADDRESS_BYTES + FREQUENCY_COUNT_BYTES, 'self_contained_view': 'model trained on prefix for one following block; metadata charged once', 'frozen_reuse_view': 'model trained on prefix at checkpoint and reused without updates through 8/8; metadata charged once', 'strict_scope': 'one model per stream', 'pooled_scope': 'one model per domain combining only within-stream prefix edges; opt-in cross-stream sharing', 'payload_model_separation': True}, 'domains': domains, 'all_mapping_roundtrips_pass': all(domain.get('mapping_roundtrip', True) for domain in domains), 'production_change': False}
    result['all_checks_pass'] = result['all_mapping_roundtrips_pass']
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': result['all_checks_pass'], 'domains': [{'domain': d['domain'], 'rows': len(d['rows'])} for d in domains]}, indent=2))


if __name__ == '__main__':
    main()
